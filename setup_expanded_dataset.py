"""
Interactive setup wizard for expanding dataset to full alphabet, numbers, and custom gestures.

This script guides you through setting up a new configuration without modifying original files.
Configuration is saved to config.json for use by the expanded scripts.
"""

import sys
from config_manager import (
    load_config, save_config, print_config,
    get_default_config, get_alphabet_config,
    get_alphabet_numbers_config, get_alphabet_numbers_custom_config,
    get_alphabet_numbers_words_config,
    create_custom_config
)


def print_menu():
    """Print main menu."""
    print('\n' + '='*60)
    print('ASL GESTURE DATASET SETUP WIZARD')
    print('='*60)
    print('\nChoose a preset configuration or create custom:')
    print('  1) Original (3 classes: 0, 1, 2)')
    print('  2) Full Alphabet (26 classes: A-Z)')
    print('  3) Alphabet + Numbers (36 classes: A-Z, 0-9)')
    print('  4) Alphabet + Numbers + Custom (46 classes: A-Z, 0-9, + gestures)')
    print('  5) Alphabet + Numbers + Words (40 classes: A-Z, 0-9, Hello, ILoveYou, Yes, Thanks)')
    print('  6) Create Custom Configuration')
    print('  7) View Current Configuration')
    print('  8) Reset to Default')
    print('  0) Exit')
    print('='*60)


def setup_custom():
    """Interactively create a custom configuration."""
    print('\n' + '='*60)
    print('CREATE CUSTOM CONFIGURATION')
    print('='*60)
    
    # Get custom classes
    print('\nEnter class names separated by commas (e.g., A,B,C,HELLO,GOODBYE)')
    print('Or enter ranges: A-Z,0-9,CUSTOM1,CUSTOM2')
    classes_input = input('Classes: ').strip()
    
    class_names = []
    for part in classes_input.split(','):
        part = part.strip()
        if '-' in part and len(part) == 3:  # Range like A-Z or 0-9
            start, end = part.split('-')
            if len(start) == 1 and len(end) == 1:
                start_ord = ord(start)
                end_ord = ord(end)
                class_names.extend([chr(i) for i in range(start_ord, end_ord + 1)])
            else:
                class_names.append(part)
        else:
            class_names.append(part)
    
    if not class_names:
        print('✗ No classes entered. Cancelling.')
        return None
    
    # Get dataset size
    while True:
        try:
            dataset_size = int(input(f'\nDataset size per class (default 150): ').strip() or '150')
            if dataset_size > 0:
                break
            print('✗ Must be > 0')
        except ValueError:
            print('✗ Invalid number')
    
    # Get description
    description = input('\nDescription (optional): ').strip() or 'Custom configuration'
    
    return create_custom_config(class_names, dataset_size, description)


def main():
    """Main wizard loop."""
    print('\n' + '='*60)
    print('ASL GESTURE EXPANSION SETUP')
    print('='*60)
    print('\nThis wizard will help you configure class names and settings.')
    print('Your configuration will be saved to config.json')
    print('Original scripts remain unchanged.\n')
    
    while True:
        print_menu()
        choice = input('Enter choice (0-8): ').strip()
        
        if choice == '0':
            print('Exiting. Goodbye!')
            sys.exit(0)
        elif choice == '1':
            config = get_default_config()
            print_config(config)
            if input('Save this configuration? (y/n): ').lower() == 'y':
                save_config(config)
                print('✓ Ready to use original scripts with 3 classes.')
        elif choice == '2':
            config = get_alphabet_config()
            print_config(config)
            if input('Save this configuration? (y/n): ').lower() == 'y':
                save_config(config)
                print('✓ Now use: python collect_imgs_expanded.py')
        elif choice == '3':
            config = get_alphabet_numbers_config()
            print_config(config)
            if input('Save this configuration? (y/n): ').lower() == 'y':
                save_config(config)
                print('✓ Now use: python collect_imgs_expanded.py')
        elif choice == '4':
            config = get_alphabet_numbers_custom_config()
            print_config(config)
            if input('Save this configuration? (y/n): ').lower() == 'y':
                save_config(config)
                print('✓ Now use: python collect_imgs_expanded.py')
        elif choice == '5':
            config = get_alphabet_numbers_words_config()
            print_config(config)
            if input('Save this configuration? (y/n): ').lower() == 'y':
                save_config(config)
                print('✓ Now use: python collect_imgs_expanded.py')
        elif choice == '6':
            config = setup_custom()
            if config:
                print_config(config)
                if input('Save this configuration? (y/n): ').lower() == 'y':
                    save_config(config)
                    print('✓ Now use: python collect_imgs_expanded.py')
        elif choice == '7':
            config = load_config()
            print_config(config)
        elif choice == '8':
            config = get_default_config()
            save_config(config)
            print('✓ Reset to default (3 classes)')
        else:
            print('✗ Invalid choice. Try again.')


if __name__ == '__main__':
    main()
