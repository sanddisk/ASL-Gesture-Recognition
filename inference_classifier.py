import pickle
import os
import sys

import cv2
import mediapipe as mp
import numpy as np


model_path = './model.p'
if not os.path.exists(model_path):
    raise SystemExit(f'Model file not found: {model_path}. Run training first.')

model_dict = pickle.load(open(model_path, 'rb'))
model = model_dict['model']


def find_working_camera(max_index=5):
    for i in range(max_index):
        cap = cv2.VideoCapture(i)
        if not cap.isOpened():
            cap.release()
            continue
        ret, frame = cap.read()
        cap.release()
        if ret and frame is not None and getattr(frame, 'size', 0) > 0:
            return i
    return None


# allow CLI override or env var
cam_index = None
if 'CAMERA_INDEX' in os.environ:
    try:
        cam_index = int(os.environ['CAMERA_INDEX'])
    except Exception:
        cam_index = None
if len(sys.argv) > 1:
    try:
        cam_index = int(sys.argv[1])
    except Exception:
        cam_index = cam_index

if cam_index is None:
    cam_index = find_working_camera(8)
if cam_index is None:
    raise SystemExit('No working camera found (tried 0-7), set CAMERA_INDEX or pass index as arg')

cap = cv2.VideoCapture(cam_index)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=0.5)

labels_dict = {0: 'A', 1: 'B', 2: 'L'}
try:
    while True:
        data_aux = []
        x_ = []
        y_ = []

        ret, frame = cap.read()
        if not ret or frame is None or getattr(frame, 'size', 0) == 0:
            # no frame; wait and continue
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break
            continue

        H, W = frame.shape[:2]

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = hands.process(frame_rgb)
        if results and results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    mp_drawing_styles.get_default_hand_landmarks_style(),
                    mp_drawing_styles.get_default_hand_connections_style())

            for hand_landmarks in results.multi_hand_landmarks:
                x_.clear()
                y_.clear()
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)

                data_aux = []
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min(x_))
                    data_aux.append(y - min(y_))

                x1 = int(min(x_) * W) - 10
                y1 = int(min(y_) * H) - 10
                x2 = int(max(x_) * W) + 10
                y2 = int(max(y_) * H) + 10

                prediction = model.predict([np.asarray(data_aux)])
                predicted_character = labels_dict.get(int(prediction[0]), '?')

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 4)
                cv2.putText(frame, predicted_character, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 0), 3,
                            cv2.LINE_AA)

        cv2.imshow('frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()