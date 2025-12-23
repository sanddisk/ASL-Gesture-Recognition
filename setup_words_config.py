#!/usr/bin/env python3
"""
Quick setup to save the alphabet + numbers + words configuration.
Run this to set up: A-Z, 0-9, HELLO, ILOVEYOU, YES, THANKS
"""

from config_manager import get_alphabet_numbers_words_config, save_config, print_config

print('\n' + '='*60)
print('SETUP: ALPHABET + NUMBERS + CUSTOM WORDS')
print('='*60)

config = get_alphabet_numbers_words_config()
print_config(config)

print(f'Classes to collect: {", ".join(config["class_names"][:10])}... and more')
print(f'Total classes: {config["number_of_classes"]}')

# Save config
if save_config(config):
    print('\n✓ Configuration saved successfully!')
    print('\nNext steps:')
    print('  1. python collect_imgs_expanded.py    (collect images for each class)')
    print('  2. python create_dataset_expanded.py   (extract hand landmarks)')
    print('  3. python train_classifier.py          (train the model)')
    print('  4. python inference_classifier_expanded.py (test detection)')
else:
    print('\n✗ Failed to save configuration.')
