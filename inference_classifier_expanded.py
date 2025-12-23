"""
Expanded inference script using configuration from config.json.

This wrapper around inference_classifier.py:
- Reads class names and settings from config.json
- Automatically maps predicted indices to class names
- Does NOT modify the original inference_classifier.py
"""

import os
import pickle
import sys
import cv2
import mediapipe as mp
import numpy as np
from config_manager import load_config
import time


def find_working_camera(max_index=5):
    """Find first working camera index."""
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


def main():
    """Main inference workflow using expanded config."""
    # Load configuration
    config = load_config()
    class_names = config['class_names']
    
    print('\n' + '='*60)
    print('EXPANDED INFERENCE - REAL-TIME GESTURE RECOGNITION')
    print('='*60)
    print(f"Configuration: {config['description']}")
    print(f"Classes: {len(class_names)} ({', '.join(class_names[:5])}, ...)")
    print('='*60 + '\n')
    
    # Check model exists
    model_path = './model.p'
    if not os.path.exists(model_path):
        raise SystemExit(f'✗ Model file not found: {model_path}. Run training first.')
    
    # Load model
    try:
        model_dict = pickle.load(open(model_path, 'rb'))
        model = model_dict['model']
        print(f'✓ Model loaded from {model_path}')
    except Exception as e:
        raise SystemExit(f'✗ Error loading model: {e}')
    
    # Setup camera
    cam_index = config.get('camera_index')
    if cam_index is None:
        print('Auto-detecting camera...')
        cam_index = find_working_camera(8)
    
    if cam_index is None:
        raise SystemExit('✗ No working camera found (tried 0-7).')
    
    print(f'✓ Using camera at index {cam_index}')
    cap = cv2.VideoCapture(cam_index)
    if not cap.isOpened():
        raise SystemExit(f'✗ Could not open camera at index {cam_index}')
    
    # Setup MediaPipe
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles
    confidence = config.get('confidence_threshold_inference', 0.5)
    
    hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=confidence)
    
    print(f'\n✓ Ready. Press Q to quit.\n')
    
    try:
        # Timing helpers for terminal output grouping/throttling
        last_print_time = 0.0
        start_of_line = True

        while True:
            ret, frame = cap.read()
            if not ret or frame is None or getattr(frame, 'size', 0) == 0:
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
                continue
            
            H, W = frame.shape[:2]
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            results = hands.process(frame_rgb)
            
            if results and results.multi_hand_landmarks:
                # Draw landmarks
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        frame,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_drawing_styles.get_default_hand_landmarks_style(),
                        mp_drawing_styles.get_default_hand_connections_style()
                    )
                
                # Predict each hand
                for hand_landmarks in results.multi_hand_landmarks:
                    x_ = []
                    y_ = []
                    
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
                    
                    # Predict
                    prediction = model.predict([np.asarray(data_aux)])
                    pred_idx = int(prediction[0])
                    
                    # Map to class name
                    predicted_class = class_names[pred_idx] if pred_idx < len(class_names) else f'Unknown({pred_idx})'

                    # Print detected sign to terminal with throttling and grouping:
                    # - don't print more often than once per second
                    # - if gap >4s prepend an extra space between groups
                    # - if gap >8s start a new line
                    now = time.time()
                    dt = now - last_print_time
                    if dt >= 1.0:
                        # Newline for very long pauses
                        if dt > 8.0:
                            print()  # end previous line
                            start_of_line = True

                        # Determine separator
                        if start_of_line:
                            sep = ''
                        else:
                            sep = '  ' if dt > 4.0 else ' '

                        # Print inline (no newline) so detections accumulate on one line
                        print(f"{sep}{predicted_class}", end='', flush=True)
                        start_of_line = False
                        last_print_time = now
                    
                    # Draw bounding box
                    x1 = int(min(x_) * W) - 10
                    y1 = int(min(y_) * H) - 10
                    x2 = int(max(x_) * W) + 10
                    y2 = int(max(y_) * H) + 10
                    
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 0), 4)
                    cv2.putText(frame, predicted_class, (x1, y1 - 10),
                               cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 0), 3, cv2.LINE_AA)
            
            cv2.imshow('ASL Gesture Recognition', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
        # finish the current output line nicely
        try:
            print('\n')
        except Exception:
            pass
    
    print('\n✓ Inference complete.')


if __name__ == '__main__':
    main()
