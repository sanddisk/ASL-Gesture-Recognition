import os
import os.path
import cv2
import sys


DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 3
dataset_size = 100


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


# Allow override through env var or CLI argument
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
    raise SystemExit('No working camera found. Tried indices 0-7. Plug in a webcam or set CAMERA_INDEX=..')

cap = cv2.VideoCapture(cam_index)

for j in range(number_of_classes):
    class_dir = os.path.join(DATA_DIR, str(j))
    if not os.path.exists(class_dir):
        os.makedirs(class_dir)

    print('Collecting data for class {}'.format(j))

    # Ready screen
    while True:
        ret, frame = cap.read()
        if not ret or frame is None or getattr(frame, 'size', 0) == 0:
            print('Warning: no frame from camera while waiting for readiness. Retrying...')
            if cv2.waitKey(100) == ord('q'):
                break
            continue

        cv2.putText(frame, 'Ready? Press "Q" to start', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2,
                    cv2.LINE_AA)
        cv2.imshow('frame', frame)
        key = cv2.waitKey(25) & 0xFF
        if key == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        if not ret or frame is None or getattr(frame, 'size', 0) == 0:
            print(f'Warning: failed to read frame for class {j}, index {counter}. Retrying...')
            if cv2.waitKey(100) == ord('q'):
                break
            continue

        cv2.imshow('frame', frame)
        cv2.waitKey(25)
        out_path = os.path.join(class_dir, f'{counter}.jpg')
        try:
            cv2.imwrite(out_path, frame)
        except Exception as e:
            print(f'Error saving {out_path}: {e}')
            break

        counter += 1

cap.release()
cv2.destroyAllWindows()