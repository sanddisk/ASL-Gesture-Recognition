"""
Expanded data collection script using configuration from config.json.

This is a wrapper around the original collect_imgs.py workflow that:
- Reads class names from config.json
- Collects images organized by class name (not just 0,1,2)
- Does NOT modify the original collect_imgs.py
"""

import os
import sys
import cv2
from config_manager import load_config


DATA_DIR = './data'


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
    """Main collection workflow using expanded config."""
    # Load configuration
    config = load_config()
    
    print('\n' + '='*60)
    print('EXPANDED DATASET COLLECTION')
    print('='*60)
    print(f"Configuration: {config['description']}")
    print(f"Classes: {', '.join(config['class_names'][:10])}", end='')
    if len(config['class_names']) > 10:
        print(f" ... (+{len(config['class_names'])-10} more)")
    else:
        print()
    print(f"Samples per class: {config['dataset_size']}")
    print('='*60 + '\n')
    
    # Ensure data directory exists
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    # Setup camera
    cam_index = config.get('camera_index')
    if cam_index is None:
        print('Auto-detecting camera...')
        cam_index = find_working_camera(8)
    
    if cam_index is None:
        raise SystemExit('✗ No working camera found (tried 0-7). Plug in a webcam or set CAMERA_INDEX in config.')
    
    print(f'✓ Using camera at index {cam_index}\n')
    
    cap = cv2.VideoCapture(cam_index)
    if not cap.isOpened():
        raise SystemExit(f'✗ Could not open camera at index {cam_index}')
    
    # Collect data for each class
    for class_idx, class_name in enumerate(config['class_names']):
        class_dir = os.path.join(DATA_DIR, class_name)
        if not os.path.exists(class_dir):
            os.makedirs(class_dir)
        
        print(f"[{class_idx+1}/{len(config['class_names'])}] Collecting data for class: {class_name}")
        
        # Wait for ready
        print('  Press "Q" to start capturing (hold gesture steady)')
        while True:
            ret, frame = cap.read()
            if not ret or frame is None or getattr(frame, 'size', 0) == 0:
                continue
            
            cv2.putText(frame, f'Ready? Press Q to start ({class_name})', (30, 50),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2, cv2.LINE_AA)
            cv2.imshow('frame', frame)
            key = cv2.waitKey(25) & 0xFF
            if key == ord('q'):
                break
        
        # Collect samples
        counter = 0
        print(f'  Capturing {config["dataset_size"]} images...')
        while counter < config['dataset_size']:
            ret, frame = cap.read()
            if not ret or frame is None or getattr(frame, 'size', 0) == 0:
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
                continue
            
            cv2.imshow('frame', frame)
            cv2.waitKey(25)
            
            out_path = os.path.join(class_dir, f'{counter}.jpg')
            try:
                cv2.imwrite(out_path, frame)
                counter += 1
                if counter % 50 == 0:
                    print(f'    {counter}/{config["dataset_size"]}', end='\r')
            except Exception as e:
                print(f'  ✗ Error saving {out_path}: {e}')
                break
        
        print(f'  ✓ Captured {counter} images for {class_name}')
    
    cap.release()
    cv2.destroyAllWindows()
    
    print('\n' + '='*60)
    print('✓ DATA COLLECTION COMPLETE')
    print('='*60)
    print(f'Images saved to {DATA_DIR}/')
    print('\nNext steps:')
    print('  1. python create_dataset_expanded.py   (extract landmarks)')
    print('  2. python train_classifier.py           (train model)')
    print('  3. python inference_classifier_expanded.py (test)')
    print('='*60 + '\n')


if __name__ == '__main__':
    main()
