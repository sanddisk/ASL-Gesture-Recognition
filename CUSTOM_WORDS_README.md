# New Feature: Custom Words + Terminal Output

## What's New

✅ **Added 4 Custom Words to Your Dataset:**
- `HELLO` 
- `ILOVEYOU` (displayed as "ILoveYou" in gestures)
- `YES`
- `THANKS`

✅ **Terminal Output:** Each detected sign now prints to the terminal in real-time

## Updated Configuration

Your new configuration includes:
- **26 letters** (A-Z)
- **10 numbers** (0-9)
- **4 custom words** (HELLO, ILOVEYOU, YES, THANKS)
- **Total: 40 classes**

**File:** `config.json`

```json
{
  "class_names": [
    "A", "B", "C", ..., "Z",
    "0", "1", "2", ..., "9",
    "HELLO", "ILOVEYOU", "YES", "THANKS"
  ],
  "number_of_classes": 40,
  "dataset_size": 150,
  "description": "ASL alphabet + numbers + 4 custom words ..."
}
```

## Quick Start

### 1. Set up the new configuration (already done!)
✓ Configuration saved to `config.json`

### 2. Collect images for the new words

**IMPORTANT:** You need to collect training images for the 4 new words!

```bash
python collect_imgs_expanded.py
```

**When prompted, collect images for:**
- `A` through `Z` (if you don't have them yet, or to improve accuracy)
- `0` through `9`
- `HELLO` — show the ASL gesture for "hello"
- `ILOVEYOU` — show the ASL gesture for "I love you"
- `YES` — show the ASL gesture for "yes"
- `THANKS` — show the ASL gesture for "thanks/thank you"

**For each class:**
- Press 'Q' at the ready screen to start
- Hold the gesture steady for ~150 images (~30 seconds)
- The images will be saved to `./data/{CLASSNAME}/`

### 3. Create the dataset

```bash
python create_dataset_expanded.py
```

This will:
- Extract hand landmarks from all images
- Create `data.pickle` with 40 classes
- Show progress and summary

### 4. Train the model

```bash
python train_classifier.py
```

Example output:
```
Loaded 6000 samples with 40 classes
Training RandomForest classifier...
85-90% of samples were classified correctly !
Model saved to model.p
```

(Accuracy will be lower with 40 classes vs 3-36, which is normal. Collect more images to improve!)

### 5. Test with real-time detection

```bash
python inference_classifier_expanded.py
```

**You'll now see:**
1. ✓ A video window showing your hand with landmarks
2. 📤 **Terminal output** showing detected signs like:
   ```
   Detected: A
   Detected: B
   Detected: HELLO
   Detected: YES
   Detected: THANKS
   ```

Press 'Q' to quit.

---

## Terminal Output Feature

### How It Works

Each time a hand gesture is detected, the name is printed to the terminal:

```bash
$ python inference_classifier_expanded.py

✓ Model loaded from ./model.p
✓ Using camera at index 0
✓ Ready. Press Q to quit.

[Camera opens...]
Detected: A
Detected: A
Detected: B
Detected: HELLO
Detected: HELLO
Detected: YES
Detected: THANKS
[Quit with Q]
```

### Use Cases

- **Logging:** Save to file for analysis
  ```bash
  python inference_classifier_expanded.py > detection_log.txt
  ```

- **Piping to other tools:** Process detections in other programs
  ```bash
  python inference_classifier_expanded.py | tee output.txt
  ```

- **Debugging:** See exactly what's being detected in real-time

---

## Updated Scripts

### New/Modified Files:

1. **`config_manager.py`** — Added `get_alphabet_numbers_words_config()`
2. **`setup_expanded_dataset.py`** — Added menu option 5 for the new preset
3. **`setup_words_config.py`** — Quick setup script (run this to activate the new config)
4. **`inference_classifier_expanded.py`** — Now prints detected signs to terminal

### Scripts Still Available:

- `collect_imgs_expanded.py` — Data collection
- `create_dataset_expanded.py` — Feature extraction
- `train_classifier.py` — Training (unchanged)

---

## Menu Options (in `setup_expanded_dataset.py`)

```
1) Original (3 classes: 0, 1, 2)
2) Full Alphabet (26 classes: A-Z)
3) Alphabet + Numbers (36 classes: A-Z, 0-9)
4) Alphabet + Numbers + Custom (46 classes: +10 gestures)
5) Alphabet + Numbers + Words (40 classes: A-Z, 0-9, HELLO, ILOVEYOU, YES, THANKS) ⭐ NEW
6) Create Custom Configuration
7) View Current Configuration
8) Reset to Default
0) Exit
```

---

## Tips for Collecting Custom Word Data

### HELLO
- Open your hand flat, move it side to side
- Variation: Palm facing outward, wiggle fingers

### ILOVEYOU
- Cross arms over chest in an "X" shape
- Or make the "I-L-Y" handshape (index, pinky, and thumb extended)
- Variation: Both hands crossing

### YES
- Make a fist with your dominant hand
- Nod it up and down (like shaking your head yes)
- Variation: Small repetitive nods

### THANKS
- Touch your fingers to your lips
- Move hand downward and outward (away from your face)
- Variation: Both hands, one on each side of face

**Pro Tips:**
- Vary distance, angles, and lighting
- Keep background clean
- Collect 150+ images per gesture
- Review images to check quality (look in `./data/{CLASS}/`)

---

## How to Switch Configurations

Want to go back to 36 classes (without the words)?

```bash
python setup_expanded_dataset.py
# Choose option 3: Alphabet + Numbers
```

Want to customize further?

```bash
python setup_expanded_dataset.py
# Choose option 6: Create Custom Configuration
# Enter your own class names
```

---

## File Structure

```
Asl_once_more/
├── config.json                              (✓ Updated with 40 classes)
├── setup_words_config.py                    (✓ New quick setup)
├── setup_expanded_dataset.py                (✓ Updated menu)
├── config_manager.py                        (✓ Added new preset)
├── collect_imgs_expanded.py                 (unchanged)
├── create_dataset_expanded.py               (unchanged)
├── train_classifier.py                      (unchanged)
├── inference_classifier_expanded.py         (✓ Added terminal output)
├── data/
│   ├── A/
│   ├── B/
│   ├── ...
│   ├── Z/
│   ├── 0/ through 9/
│   ├── HELLO/                               (✓ New)
│   ├── ILOVEYOU/                            (✓ New)
│   ├── YES/                                 (✓ New)
│   └── THANKS/                              (✓ New)
├── data.pickle                              (will be updated after retraining)
└── model.p                                  (will be updated after retraining)
```

---

## Next Steps

1. ✅ Configuration saved
2. 📸 **Collect images** for all 40 classes: `python collect_imgs_expanded.py`
3. 🔧 **Create dataset**: `python create_dataset_expanded.py`
4. 🏋️ **Train model**: `python train_classifier.py`
5. 🎬 **Test detection**: `python inference_classifier_expanded.py`
6. 📊 **Watch terminal output** as signs are detected!

---

## Troubleshooting

**No terminal output?**
- Make sure you're running `inference_classifier_expanded.py` (not the original)
- Check that a hand is detected in the video window

**Low accuracy with many classes?**
- Collect more images per gesture (200+ instead of 150)
- Ensure clear hand visibility
- Check lighting and background consistency
- Try fewer classes first to verify setup works

**Want to add more words?**
```bash
python setup_expanded_dataset.py
# Choose option 6: Create Custom Configuration
# Example: A-Z,0-9,HELLO,ILOVEYOU,YES,THANKS,PLEASE,SORRY
```

---

## Summary

| Feature | Before | After |
|---------|--------|-------|
| Classes | 36 (A-Z, 0-9) | 40 (A-Z, 0-9, + 4 words) |
| Terminal Output | ❌ No | ✅ Yes (prints each detection) |
| Custom Words | ❌ No | ✅ Yes (HELLO, ILOVEYOU, YES, THANKS) |
| Detection Logging | ❌ No | ✅ Yes (pipe output to file) |

All original scripts preserved. New features use expanded scripts (`_expanded.py`).

Enjoy! 🎉
