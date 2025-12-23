import os
import pickle

import mediapipe as mp
import cv2


mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

DATA_DIR = './data'

data = []
labels = []

with mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3) as hands:
    for dir_ in sorted(os.listdir(DATA_DIR)):
        dir_path = os.path.join(DATA_DIR, dir_)
        if not os.path.isdir(dir_path):
            continue
        for img_path in sorted(os.listdir(dir_path)):
            data_aux = []

            x_ = []
            y_ = []

            img_file = os.path.join(dir_path, img_path)
            img = cv2.imread(img_file)
            if img is None:
                print(f'Warning: could not read image {img_file}, skipping')
                continue

            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            results = hands.process(img_rgb)
            if not results or not results.multi_hand_landmarks:
                # no hands detected; skip
                continue

            for hand_landmarks in results.multi_hand_landmarks:
                x_.clear()
                y_.clear()
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)

                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    data_aux.append(x - min(x_))
                    data_aux.append(y - min(y_))

            data.append(data_aux)
            labels.append(dir_)

with open('data.pickle', 'wb') as f:
    pickle.dump({'data': data, 'labels': labels}, f)