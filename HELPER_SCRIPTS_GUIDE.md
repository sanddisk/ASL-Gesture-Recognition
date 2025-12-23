# Helper Scripts: Safe Expansion Guide

This document explains how to use the new helper scripts to expand your dataset **without modifying the original files**.

## New Files Created

| File | Purpose |
|------|---------|
| `config_manager.py` | Manages class configuration (reads/writes config.json) |
| `setup_expanded_dataset.py` | Interactive wizard to set up class names |
| `collect_imgs_expanded.py` | Data collection using config.json |
| `create_dataset_expanded.py` | Dataset creation using config.json |
| `inference_classifier_expanded.py` | Real-time inference using config.json |
| `config.json` | Configuration file (created by setup wizard) |

## Why These Scripts?

- **Original files remain untouched** — If something goes wrong, your original scripts are always there as a fallback
- **Configuration-driven** — All class settings stored in `config.json`, not hardcoded
- **Easy to switch** — Switch between 3-class and 38-class configs with one command
- **Safe expansion** — Test expanded setup without affecting working code

## Quick Start: Expand to Full Alphabet (A-Z)

### Step 1: Run Setup Wizard

```bash
.venv\Scripts\activate.bat
python setup_expanded_dataset.py
```

**What you'll see:**
```
============================================================
ASL GESTURE DATASET SETUP WIZARD
============================================================

Choose a preset configuration or create custom:
  1) Original (3 classes: 0, 1, 2)
  2) Full Alphabet (26 classes: A-Z)
  3) Alphabet + Numbers (36 classes: A-Z, 0-9)
  4) Alphabet + Numbers + Custom (46 classes: A-Z, 0-9, + gestures)
  5) Create Custom Configuration
  6) View Current Configuration
  7) Reset to Default
  0) Exit

============================================================
Enter choice (0-7):
```

Choose `2` for Full Alphabet:
```
Enter choice (0-7): 2
```

**Confirm and save:**
```
Save this configuration? (y/n): y
✓ Configuration saved to config.json
```

### Step 2: Collect Images Using Expanded Script

```bash
python collect_imgs_expanded.py
```

**What happens:**
- Script reads `config.json` (26 classes: A-Z)
- Creates folders `./data/A/`, `./data/B/`, ..., `./data/Z/`
- For each class, prompts you to press 'Q' to start capturing
- Collects 150 images per gesture (customizable in config)
- Total time: ~2-3 minutes per class × 26 ≈ 50 minutes

### Step 3: Create Dataset

```bash
python create_dataset_expanded.py
```

**Output:**
- Processes all images in `./data/A/`, `./data/B/`, etc.
- Extracts hand landmarks using MediaPipe
- Creates `data.pickle` with 26 classes
- Prints summary showing samples per class

### Step 4: Train (Using Original Script)

```bash
del model.p
python train_classifier.py
```

**Output:**
- Trains RandomForest on all 26 classes
- Prints accuracy (typically 85-95% for full alphabet)
- Creates `model.p`

### Step 5: Run Inference (Using Expanded Script)

```bash
python inference_classifier_expanded.py
```

**Features:**
- Reads `config.json` to map predictions to class names
- Shows gesture names (A, B, C, ...) instead of indices
- Real-time webcam recognition

---

## Preset Configurations

### 1. Original (3 classes)

```bash
python setup_expanded_dataset.py
# Choose: 1
```

Classes: `0, 1, 2`
- Uses original scripts (`collect_imgs.py`, `create_dataset.py`, `inference_classifier.py`)
- Dataset size: 100 samples/class

### 2. Full Alphabet (26 classes)

```bash
python setup_expanded_dataset.py
# Choose: 2
```

Classes: `A, B, C, ..., Z`
- Uses expanded scripts (`collect_imgs_expanded.py`, etc.)
- Dataset size: 150 samples/class
- Typical accuracy: 85-95%

### 3. Alphabet + Numbers (36 classes)

```bash
python setup_expanded_dataset.py
# Choose: 3
```

Classes: `A-Z, 0-9`
- Dataset size: 150 samples/class
- Typical accuracy: 80-90%

### 4. Alphabet + Numbers + Custom (46 classes)

```bash
python setup_expanded_dataset.py
# Choose: 4
```

Classes: `A-Z, 0-9, HELLO, GOODBYE, THANK_YOU, YES, NO, STOP, LOVE, PEACE, OK, THUMBS_UP`
- Dataset size: 150 samples/class
- Typical accuracy: 70-85%

### 5. Create Custom Configuration

```bash
python setup_expanded_dataset.py
# Choose: 5
```

**Example:**
```
Enter class names separated by commas: A-Z,0-9,THUMBS_UP,PEACE
Dataset size per class (default 150): 200
Description (optional): My custom ASL + 2 extra gestures
```

Classes: `A, B, ..., Z, 0, 1, ..., 9, THUMBS_UP, PEACE`

---

## Workflow Comparison

### Original Workflow (3 classes)
```bash
python collect_imgs.py          # Images → ./data/0/, ./data/1/, ./data/2/
python create_dataset.py        # Extract landmarks → data.pickle
python train_classifier.py      # Train → model.p
python inference_classifier.py  # Real-time recognition
```

### Expanded Workflow (using helpers)
```bash
python setup_expanded_dataset.py      # ← Configure classes first
python collect_imgs_expanded.py       # Images → ./data/A/, ./data/B/, ...
python create_dataset_expanded.py     # Extract landmarks → data.pickle
python train_classifier.py            # Train (same as original)
python inference_classifier_expanded.py # Real-time recognition
```

---

## Switching Configurations

You can easily switch between configurations without re-collecting all images:

### Save your current data, switch to alphabet config:

```bash
# Back up your current data
mkdir backup
move data data_original
move data.pickle data_original\

# Setup alphabet config
python setup_expanded_dataset.py
# Choose: 2

# Collect new alphabet data
python collect_imgs_expanded.py

# Create new dataset
python create_dataset_expanded.py

# If you want to go back:
move data data_alphabet
move data data_original
move data.pickle .
```

---

## Troubleshooting

### Q: "config.json not found"
**A:** Run `setup_expanded_dataset.py` to create it:
```bash
python setup_expanded_dataset.py
# Choose a preset or create custom
```

### Q: "No images found for class X"
**A:** The folder `./data/X/` is empty or doesn't exist. Run data collection:
```bash
python collect_imgs_expanded.py
```

### Q: Low accuracy with many classes
**A:** Increase samples per class in config:
```bash
python setup_expanded_dataset.py
# Choose: 5 (Create Custom)
# Increase "Dataset size per class" to 200+
```

### Q: Want to use original scripts with custom classes?
**A:** You'll need to manually edit the original files. The expanded scripts are designed to avoid this. If you absolutely must edit originals, keep backups first:
```bash
copy collect_imgs.py collect_imgs.backup.py
copy inference_classifier.py inference_classifier.backup.py
```

### Q: How do I see the current config?
**A:** Run setup wizard and choose option 6:
```bash
python setup_expanded_dataset.py
# Choose: 6
```

Or view `config.json` in a text editor:
```bash
type config.json
```

---

## Advanced: Custom Gestures

To add custom gestures (beyond ASL alphabet):

```bash
python setup_expanded_dataset.py
# Choose: 5 (Create Custom)

# Enter classes:
# A-Z,0-9,HELLO,THUMBS_UP,PEACE,MY_CUSTOM_GESTURE
```

Then collect images:
```bash
python collect_imgs_expanded.py
```

The script will:
1. Create folder `./data/MY_CUSTOM_GESTURE/`
2. Prompt you to perform that gesture
3. Collect 150 (or your configured amount) images

---

## Key Features of Helper Scripts

✅ **Non-destructive** — Original scripts never modified
✅ **Flexible** — Easy to switch between configs
✅ **Safe** — Fallback to originals anytime
✅ **User-friendly** — Interactive wizard (no file editing)
✅ **Powerful** — Support unlimited custom gestures
✅ **Reproducible** — Config saved to `config.json` for portability

---

## FAQ

**Q: Can I use the original scripts with expanded data?**  
A: Yes, but you'll need to manually edit the class labels in `inference_classifier.py`. The expanded scripts handle this automatically.

**Q: What if I make a mistake with the config?**  
A: Just run `setup_expanded_dataset.py` again and choose a different option. Previous data remains in `./data/`.

**Q: Can I have multiple configs?**  
A: Yes! Manually rename `config.json`:
```bash
copy config.json config_alphabet.json
copy config.json config_numbers.json
# Edit each one or run setup_expanded_dataset.py again
```
Then edit `config_manager.py` to load from the desired file.

**Q: Why are there separate expanded scripts?**  
A: To keep originals as a safe fallback. If expanded scripts have bugs, your original setup still works perfectly.

---

## Summary

1. **Run setup wizard:** `python setup_expanded_dataset.py`
2. **Collect images:** `python collect_imgs_expanded.py`
3. **Create dataset:** `python create_dataset_expanded.py`
4. **Train:** `python train_classifier.py` (same as before)
5. **Infer:** `python inference_classifier_expanded.py`

All configuration changes are stored in `config.json` — no file editing needed!
