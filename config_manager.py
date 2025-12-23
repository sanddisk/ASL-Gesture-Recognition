"""
Configuration manager for ASL gesture recognition project.

Manages class definitions and dataset settings without modifying original scripts.
Stores configuration in config.json for easy editing and reuse.
"""

import json
import os


CONFIG_FILE = 'config.json'


def load_config():
    """Load configuration from config.json; return defaults if not found."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f'Warning: could not load {CONFIG_FILE}: {e}')
    return get_default_config()


def save_config(config):
    """Save configuration to config.json."""
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        print(f'✓ Configuration saved to {CONFIG_FILE}')
        return True
    except Exception as e:
        print(f'✗ Error saving config: {e}')
        return False


def get_default_config():
    """Return default (original 3-class) configuration."""
    return {
        'class_names': ['0', '1', '2'],  # Original 3 classes
        'number_of_classes': 3,
        'dataset_size': 100,
        'camera_index': None,  # Auto-detect
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': 'Original 3-class dataset (classes 0, 1, 2)'
    }


def get_alphabet_config():
    """Return full alphabet (A-Z) configuration."""
    return {
        'class_names': list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
        'number_of_classes': 26,
        'dataset_size': 150,
        'camera_index': None,
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': 'Full ASL alphabet (A-Z), 26 classes'
    }


def get_alphabet_numbers_config():
    """Return alphabet + numbers (A-Z, 0-9) configuration."""
    return {
        'class_names': list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'),
        'number_of_classes': 36,
        'dataset_size': 150,
        'camera_index': None,
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': 'ASL alphabet + numbers (A-Z, 0-9), 36 classes'
    }


def get_alphabet_numbers_custom_config():
    """Return alphabet + numbers + custom gestures configuration."""
    return {
        'class_names': list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + [
            'HELLO', 'GOODBYE', 'THANK_YOU', 'YES', 'NO', 'STOP',
            'LOVE', 'PEACE', 'OK', 'THUMBS_UP'
        ],
        'number_of_classes': 46,
        'dataset_size': 150,
        'camera_index': None,
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': 'ASL alphabet + numbers + 10 custom gestures, 46 classes'
    }


def get_alphabet_numbers_words_config():
    """Return alphabet + numbers + custom words configuration."""
    return {
        'class_names': list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + [
            'HELLO', 'ILOVEYOU', 'YES', 'THANKS'
        ],
        'number_of_classes': 40,
        'dataset_size': 150,
        'camera_index': None,
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': 'ASL alphabet + numbers + 4 custom words (HELLO, ILOVEYOU, YES, THANKS), 40 classes'
    }


def create_custom_config(class_names, dataset_size=150, description='Custom'):
    """Create a custom configuration."""
    return {
        'class_names': class_names,
        'number_of_classes': len(class_names),
        'dataset_size': dataset_size,
        'camera_index': None,
        'confidence_threshold_collect': 0.3,
        'confidence_threshold_inference': 0.5,
        'description': description
    }


def print_config(config):
    """Pretty-print configuration."""
    print('\n' + '='*60)
    print('CURRENT CONFIGURATION')
    print('='*60)
    print(f"Description: {config.get('description', 'N/A')}")
    print(f"Number of classes: {config['number_of_classes']}")
    print(f"Dataset size per class: {config['dataset_size']}")
    print(f"Classes: {', '.join(config['class_names'][:10])}", end='')
    if len(config['class_names']) > 10:
        print(f", ... (+{len(config['class_names'])-10} more)")
    else:
        print()
    print(f"Camera index: {config['camera_index'] if config['camera_index'] is not None else 'Auto-detect'}")
    print('='*60 + '\n')


if __name__ == '__main__':
    # Demo/test
    config = load_config()
    print_config(config)
    print(f'Classes: {config["class_names"]}')
