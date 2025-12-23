"""
Quick fix to convert string labels in data.pickle to numeric indices.
This is needed for inference_classifier_expanded.py to work correctly.
"""

import pickle
from config_manager import load_config

# Load config to get class names in order
config = load_config()
class_names = config['class_names']

# Create mapping from class name to index
name_to_idx = {name: idx for idx, name in enumerate(class_names)}

print("Converting labels in data.pickle...")
print(f"Classes: {class_names}")
print(f"Mapping: {name_to_idx}\n")

# Load pickle
with open('data.pickle', 'rb') as f:
    data_dict = pickle.load(f)

data = data_dict['data']
labels = data_dict['labels']

print(f"Current labels (first 5): {labels[:5]}")
print(f"Label type: {type(labels[0])}")

# Convert string labels to numeric indices
new_labels = []
for label in labels:
    if isinstance(label, str):
        # Convert string to index
        idx = name_to_idx.get(label)
        if idx is None:
            print(f"WARNING: Unknown class '{label}', skipping")
            continue
        new_labels.append(idx)
    else:
        # Already numeric
        new_labels.append(label)

print(f"\nConverted labels (first 5): {new_labels[:5]}")
print(f"Converted label type: {type(new_labels[0])}")

# Save back
with open('data.pickle', 'wb') as f:
    pickle.dump({'data': data, 'labels': new_labels}, f)

print(f"\n✓ Saved converted labels to data.pickle")
print(f"  Total samples: {len(new_labels)}")
print(f"  Unique classes: {len(set(new_labels))}")
