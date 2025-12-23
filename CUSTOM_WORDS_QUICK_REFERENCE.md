# Quick Reference: Custom Words + Terminal Output

## What You Now Have

✅ **40 Classes:**
- A, B, C, ..., Z (26 letters)
- 0, 1, 2, ..., 9 (10 numbers)  
- **HELLO, ILOVEYOU, YES, THANKS** (4 custom words) ⭐ NEW

✅ **Terminal Printing:** Each detected gesture prints to terminal

## Quickest Start (3 Steps)

### Step 1: Activate & Setup Configuration
```bash
# Already done! Config is in config.json with 40 classes
# You can verify:
type config.json
```

### Step 2: Collect Images
```bash
python collect_imgs_expanded.py
```
- You'll be prompted for each class (A through Z, 0 through 9, HELLO, ILOVEYOU, YES, THANKS)
- Press 'Q' to start capturing for each class
- ~150 images per class (~30 seconds each)

### Step 3: Train & Test
```bash
# Extract features
python create_dataset_expanded.py

# Train model
python train_classifier.py

# Test with detection printing
python inference_classifier_expanded.py
```

**Terminal output while running inference:**
```
Detected: A
Detected: HELLO
Detected: YES
Detected: THANKS
```

---

## Menu System (if needed)

```bash
python setup_expanded_dataset.py
```

**Menu options:**
- `1` - Original (3 classes)
- `2` - Full Alphabet (26 classes)
- `3` - Alphabet + Numbers (36 classes) 
- `4` - Alphabet + Numbers + 10 gestures (46 classes)
- `5` - **Alphabet + Numbers + 4 Words (40 classes)** ⭐ CURRENT
- `6` - Custom (enter your own)
- `7` - View current config
- `8` - Reset to default
- `0` - Exit

---

## File Changes

| File | Change |
|------|--------|
| `config.json` | Updated with 40 classes including HELLO, ILOVEYOU, YES, THANKS |
| `config_manager.py` | Added `get_alphabet_numbers_words_config()` function |
| `setup_expanded_dataset.py` | Added menu option 5 for new preset |
| `setup_words_config.py` | Quick setup script for this config |
| `inference_classifier_expanded.py` | **Prints detected signs to terminal** ⭐ NEW |

---

## Custom Words: How to Perform

### 🖐️ HELLO
- Open hand flat, move side to side
- Or: Palm out, wave hand

### 💕 ILOVEYOU  
- Make "I-L-Y" handshape:
  - Index finger ↑
  - Pinky finger ↑
  - Thumb ↑
- Middle & ring fingers down
- Variation: Cross both arms in X shape over chest

### ✅ YES
- Make a fist
- Nod it up and down (like nodding head)
- Small repetitive movements

### 🙏 THANKS
- Fingers touch your chin/lips
- Move hand downward and outward
- Flat hand, palm toward face

---

## Expected Accuracy

| Classes | Typical Accuracy | Tips |
|---------|------------------|------|
| 3 | 95-100% | ✓ Working baseline |
| 36 | 85-95% | ✓ Good with varied data |
| 40 | 80-92% | ✓ Collect extra samples for words |

**To improve accuracy:**
- Collect 200+ images per gesture instead of 150
- Vary lighting, distance, hand position, background
- Make sure gestures are clearly distinct
- Re-train after collecting more data

---

## Common Commands

```bash
# Set up custom words config
python setup_words_config.py

# Collect training images
python collect_imgs_expanded.py

# Extract hand landmarks from images
python create_dataset_expanded.py

# Train the classifier
python train_classifier.py

# Real-time detection (with terminal output)
python inference_classifier_expanded.py

# View current configuration
python setup_expanded_dataset.py
# Then choose: 7

# Reset to original 3 classes
python setup_expanded_dataset.py
# Then choose: 8
```

---

## Saving Terminal Output to File

```bash
# Save all detections to a file
python inference_classifier_expanded.py > detections.txt

# Save with timestamps (PowerShell)
python inference_classifier_expanded.py | Tee-Object detections.txt
```

Example output file:
```
Detected: A
Detected: A
Detected: HELLO
Detected: HELLO
Detected: YES
Detected: THANKS
Detected: THANKS
```

---

## Switching Configurations

Want to go back to just 36 classes (without custom words)?

```bash
python setup_expanded_dataset.py
# Choose: 3
```

Want fully custom classes?

```bash
python setup_expanded_dataset.py
# Choose: 6
# Enter your classes (e.g., A-Z,0-9,CUSTOM1,CUSTOM2)
```

---

## Troubleshooting

**Q: No terminal output when running inference?**
- A: Make sure you're running `inference_classifier_expanded.py` (with `_expanded`)
- Check that hands are detected in the video window

**Q: Camera not found?**
- A: Try: `python inference_classifier_expanded.py 1` (camera index 1)

**Q: Low accuracy?**
- A: Collect more images (~200 per class) with varied backgrounds/angles

**Q: Want different words?**
- A: Use `setup_expanded_dataset.py` option 6 to create custom config

---

## Current Configuration

```
Classes: 40
├─ A through Z (26)
├─ 0 through 9 (10)
└─ HELLO, ILOVEYOU, YES, THANKS (4)

Dataset size: 150 images per class
Camera: Auto-detect
Status: Ready to use!
```

Check `config.json` to see full details.

---

## Next Steps

1. 📸 **Collect images:** `python collect_imgs_expanded.py`
2. 🔧 **Build dataset:** `python create_dataset_expanded.py`
3. 🏋️ **Train model:** `python train_classifier.py`
4. 🎬 **Test detection:** `python inference_classifier_expanded.py`
5. 📊 **Watch terminal** for detected gestures!

Good luck! 🚀
