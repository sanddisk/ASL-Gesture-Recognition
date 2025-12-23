#!/usr/bin/env python3
"""
Quick test to verify inference with terminal output.
This tests with the current model (36 classes from before) to show the detection printing.
"""

import pickle
import numpy as np
from config_manager import load_config

# Load model and config
config = load_config()
model_dict = pickle.load(open('./model.p', 'rb'))
model = model_dict['model']

print(f'\n✓ Model loaded')
print(f'✓ Configuration loaded: {config["description"]}')
print(f'\nClasses ({config["number_of_classes"]}): {", ".join(config["class_names"][:10])}...\n')

# Create fake hand landmark data for testing
print('Testing predictions (simulating hand detections):\n')

# Generate random feature vectors to test
for test_idx in range(5):
    fake_features = np.random.rand(42)  # 42 features for hand landmarks
    pred = model.predict([fake_features])
    pred_idx = int(pred[0])
    
    # Map to class name
    if pred_idx < len(config['class_names']):
        predicted_class = config['class_names'][pred_idx]
    else:
        predicted_class = f'Unknown({pred_idx})'
    
    print(f'Test {test_idx + 1}: Detected: {predicted_class}')

print('\n✓ Terminal printing is working!')
print('\nWhen you run inference_classifier_expanded.py, each detected sign will print like:')
print('  Detected: HELLO')
print('  Detected: YES')
print('  Detected: A')
print('  etc.')
