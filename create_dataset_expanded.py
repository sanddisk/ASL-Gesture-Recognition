"""
Expanded dataset creation script using configuration from config.json.

This wrapper around create_dataset.py:
- Reads class names and settings from config.json
- Processes images organized by class name
- Uses MediaPipe to extract hand landmarks
- Produces data.pickle compatible with training
- Does NOT modify the original create_dataset.py
"""

import os
import pickle
import mediapipe as mp
import cv2
from config_manager import load_config


DATA_DIR = './data'
OUTPUT_FILE = 'data.pickle'


def main():
    """Main dataset creation workflow using expanded config."""
    # Load configuration
    config = load_config()
    
    print('\n' + '='*60)
    print('EXPANDED DATASET CREATION')
    print('='*60)
    print(f"Configuration: {config['description']}")
    print(f"Input directory: {DATA_DIR}/")
    print(f"Output file: {OUTPUT_FILE}")
    print('='*60 + '\n')
    
    # Initialize MediaPipe
    mp_hands = mp.solutions.hands
    confidence = config.get('confidence_threshold_collect', 0.3)
    
    data = []
    labels = []
    skipped_images = 0
    processed_images = 0
    
    print('Processing images...\n')
    
    with mp_hands.Hands(static_image_mode=True, min_detection_confidence=confidence) as hands:
        # Iterate through class directories
        for class_idx, class_name in enumerate(config['class_names']):
            class_dir = os.path.join(DATA_DIR, class_name)
            
            if not os.path.isdir(class_dir):
                print(f'⚠ Skipping {class_name}: directory not found ({class_dir})')
                continue
            
            class_images = sorted(os.listdir(class_dir))
            class_processed = 0
            class_skipped = 0
            
            for img_path in class_images:
                img_file = os.path.join(class_dir, img_path)
                
                # Read image
                img = cv2.imread(img_file)
                if img is None:
                    print(f'  ✗ Could not read {img_file}')
                    class_skipped += 1
                    skipped_images += 1
                    continue
                
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                
                # Detect hands
                results = hands.process(img_rgb)
                if not results or not results.multi_hand_landmarks:
                    class_skipped += 1
                    skipped_images += 1
                    continue
                
                # Extract landmarks for each hand
                for hand_landmarks in results.multi_hand_landmarks:
                    x_ = []
                    y_ = []
                    
                    # Collect coordinates
                    for i in range(len(hand_landmarks.landmark)):
                        x = hand_landmarks.landmark[i].x
                        y = hand_landmarks.landmark[i].y
                        x_.append(x)
                        y_.append(y)
                    
                    # Normalize and append
                    data_aux = []
                    for i in range(len(hand_landmarks.landmark)):
                        x = hand_landmarks.landmark[i].x
                        y = hand_landmarks.landmark[i].y
                        data_aux.append(x - min(x_))
                        data_aux.append(y - min(y_))
                    
                    data.append(data_aux)
                    labels.append(class_idx)  # Store numeric index, not class name
                    class_processed += 1
                    processed_images += 1
            
            status_str = f'[{class_idx+1}/{len(config["class_names"])}] {class_name}: {class_processed} processed'
            if class_skipped > 0:
                status_str += f', {class_skipped} skipped (no hands detected)'
            print(status_str)
    
    print('\n' + '='*60)
    print(f'✓ Total processed: {processed_images} samples')
    print(f'⚠ Total skipped: {skipped_images} images (no hands detected or unreadable)')
    print('='*60)
    
    if len(data) == 0:
        raise SystemExit('✗ No valid samples found. Check your images and try again.')
    
    # Save dataset
    print(f'\nSaving to {OUTPUT_FILE}...')
    with open(OUTPUT_FILE, 'wb') as f:
        pickle.dump({'data': data, 'labels': labels}, f)
    
    print(f'✓ Dataset saved: {len(data)} samples, {len(set(labels))} unique classes')
    
    # Print summary
    print('\nClass distribution:')
    class_counts = {}
    for label in labels:
        class_counts[label] = class_counts.get(label, 0) + 1
    for class_name in sorted(class_counts.keys()):
        print(f'  {class_name}: {class_counts[class_name]} samples')
    
    print('\n' + '='*60)
    print('Next steps:')
    print('  1. python train_classifier.py           (train model)')
    print('  2. python inference_classifier_expanded.py (test)')
    print('='*60 + '\n')


if __name__ == '__main__':
    main()
