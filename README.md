# ASL Hand Gesture Recognition

A machine learning project to collect, process, and classify American Sign Language (ASL) hand gestures using MediaPipe and scikit-learn.

## Prerequisites

- **Python 3.11** (or compatible version)
- Windows, macOS, or Linux
- A webcam or compatible camera device (optional, for collection and inference)

## Setup

### 1. Create and Activate Virtual Environment

It is **strongly recommended** to use a virtual environment to avoid conflicts with system packages (especially TensorFlow/protobuf conflicts).

**Windows (cmd):**
```bash
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Note:** The `requirements.txt` pins are compatible with Python 3.11:
- `opencv-python==4.11.0.86` (camera and image processing)
- `mediapipe==0.10.21` (hand landmark detection)
- `scikit-learn==1.2.0` (RandomForest classifier)

If you see protobuf/TensorFlow import errors, ensure you are running from inside the virtual environment (`.venv`).

## Project Workflow

### Step 1: Collect Training Images

Run `collect_imgs.py` to capture hand gesture images for your dataset.

```bash
python collect_imgs.py
```

**Features:**
- Auto-detects available camera (tries indices 0–7).
- Override camera index using CLI argument or environment variable:
  ```bash
  python collect_imgs.py 1              # Use camera index 1
  set CAMERA_INDEX=2 && python collect_imgs.py  # Use camera index 2
  ```
- Collects images for 3 classes (labeled 0, 1, 2) by default.
- Press 'Q' at the ready screen to start capturing for a class.
- Images are saved to `./data/{class}/` directory.

### Step 2: Create Dataset from Images

Run `create_dataset.py` to extract hand landmarks from images using MediaPipe.

```bash
python create_dataset.py
```

**Output:**
- `data.pickle` — pickle file containing:
  - `data` — list of normalized hand landmark features (one per image with detected hands)
  - `labels` — corresponding class labels

**Note:** Images without detected hands are automatically skipped; unreadable images are warned about and skipped.

### Step 3: Train Classifier

Run `train_classifier.py` to train a RandomForest classifier on the extracted features.

```bash
python train_classifier.py
```

**Output:**
- Prints the accuracy on the test set (e.g., "100.0% of samples were classified correctly !")
- `model.p` — trained model file ready for inference

### Step 4: Run Inference (Real-time Prediction)

Run `inference_classifier.py` to perform real-time hand gesture recognition using your webcam.

```bash
python inference_classifier.py
```

**Features:**
- Displays video feed with bounding boxes around detected hands.
- Shows predicted class label (A, B, or L by default; edit `labels_dict` to customize).
- Auto-detects available camera or override:
  ```bash
  python inference_classifier.py 1              # Use camera index 1
  set CAMERA_INDEX=2 && python inference_classifier.py  # Use camera index 2
  ```
- Press 'Q' to quit.

## File Descriptions

| File | Purpose |
|------|---------|
| `collect_imgs.py` | Capture training images from webcam |
| `create_dataset.py` | Extract hand landmarks and create `data.pickle` |
| `train_classifier.py` | Train RandomForest classifier; create `model.p` |
| `inference_classifier.py` | Real-time hand gesture recognition |
| `requirements.txt` | Python package dependencies |
| `data/` | Directory for training images (organized by class) |
| `data.pickle` | Serialized training dataset |
| `model.p` | Trained classifier model |

## Troubleshooting

### No camera found
- Ensure your webcam is connected and not in use by another application.
- Try specifying a different camera index:
  ```bash
  python collect_imgs.py 0
  python inference_classifier.py 1
  ```
- On Windows, close Teams, Zoom, or browser calls that may lock the camera.

### Import errors (e.g., `cannot import name 'runtime_version' from 'google.protobuf'`)
- **Make sure you are using the virtual environment:**
  ```bash
  .venv\Scripts\activate.bat  # Windows
  source .venv/bin/activate    # macOS/Linux
  ```
- Do not run scripts using the system Python interpreter.
- If you accidentally installed mediapipe in the global Python environment, the system TensorFlow/protobuf may conflict. Use only the `.venv`.

### Training hangs or produces no output
- Ensure `data.pickle` exists and contains samples:
  ```bash
  python -c "import pickle; d=pickle.load(open('data.pickle','rb')); print(f'{len(d[\"data\"])} samples')"
  ```
- Ensure sufficient training data (at least a few dozen images per class).

### cv2.imshow assertion error
- This can happen if:
  - The camera is not available or returns empty frames.
  - The scripts now detect and skip empty frames automatically.
  - Try a different camera index or ensure the camera is working.

## Customization

### Basic Settings

- **Number of classes:** Edit the `number_of_classes` variable in `collect_imgs.py`.
- **Dataset size per class:** Edit the `dataset_size` variable in `collect_imgs.py`.
- **Gesture labels:** Edit `labels_dict` in `inference_classifier.py` to map class indices to gesture names.
- **MediaPipe confidence threshold:** Adjust `min_detection_confidence` in `create_dataset.py` and `inference_classifier.py` (default: 0.3 for collection, 0.5 for inference).

### Expanding to Full Alphabet, Numbers, and Custom Gestures

Follow these steps to expand your project to recognize the full ASL alphabet (A-Z), numbers (0-9), and other custom gestures:

#### Step 1: Update `collect_imgs.py` to Support More Classes

Edit `collect_imgs.py` and modify the top section:

```python
# OLD:
number_of_classes = 3
dataset_size = 100

# NEW (for A-Z + 0-9 + custom gestures):
# Define class names (26 letters + 10 numbers + custom = 38 total)
class_names = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + ['HELLO', 'THANK_YOU']
number_of_classes = len(class_names)  # Now 38
dataset_size = 150  # Increase per-class samples for better accuracy
```

Then update the data directory creation loop to use class names:

```python
# OLD:
for j in range(number_of_classes):
    if not os.path.exists(os.path.join(DATA_DIR, str(j))):
        os.makedirs(os.path.join(DATA_DIR, str(j)))
    print('Collecting data for class {}'.format(j))

# NEW:
for j, class_name in enumerate(class_names):
    class_dir = os.path.join(DATA_DIR, class_name)
    if not os.path.exists(class_dir):
        os.makedirs(class_dir)
    print(f'Collecting data for class {j}: {class_name}')
    # Rest of the code stays the same, it will save to DATA_DIR/{class_name}/
```

**Result:** Your `./data/` directory will now have subdirectories: `A/`, `B/`, `C/`, ..., `Z/`, `0/`, `1/`, ..., `9/`, `HELLO/`, `THANK_YOU/`, etc.

#### Step 2: Collect Training Images for All Classes

Run the updated `collect_imgs.py`:

```bash
python collect_imgs.py
```

**What to expect:**
- Script will ask you to collect images for each class in order: A, B, C, ..., Z, 0, 1, ..., 9, HELLO, THANK_YOU.
- For each class, press 'Q' to start the timer, then hold the gesture steady while ~150 images are captured.
- Total time: ~1-2 minutes per class × 38 classes ≈ 1-2 hours to collect all data.

**Tips for better data:**
- Vary hand position, angle, distance, and lighting for each class.
- Collect images with different hand sizes and skin tones if possible.
- Keep background clean and consistent.

#### Step 3: Create Dataset

Once all images are collected, extract hand landmarks:

```bash
python create_dataset.py
```

**Output:**
- Updated `data.pickle` with all 38 classes' hand landmarks.
- Check the console output to see how many samples were extracted per class.

#### Step 4: Update `inference_classifier.py` with New Labels

Edit the `labels_dict` in `inference_classifier.py`:

```python
# OLD:
labels_dict = {0: 'A', 1: 'B', 2: 'L'}

# NEW:
class_names = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + ['HELLO', 'THANK_YOU']
labels_dict = {i: name for i, name in enumerate(class_names)}
```

#### Step 5: Retrain the Classifier

Delete the old model and retrain:

```bash
del model.p
python train_classifier.py
```

**Output:**
- New `model.p` trained on all 38 classes.
- Accuracy will be lower than before (3 classes → 38 classes), typically 70-95% depending on data quality.

#### Step 6: Run Inference

```bash
python inference_classifier.py
```

The script will now recognize gestures A-Z, 0-9, and custom gestures (HELLO, THANK_YOU).

---

### Advanced: Adding Custom Gestures (Beyond ASL Alphabet)

You can add any custom gesture by:

1. **Define custom gesture names** in `collect_imgs.py`:
   ```python
   class_names = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') + [
       'HELLO', 'GOODBYE', 'THANK_YOU', 'YES', 'NO', 'STOP',
       'LOVE', 'PEACE', 'OK', 'THUMBS_UP'
   ]
   ```

2. **Collect images** for each custom gesture using `collect_imgs.py`.

3. **Map labels in inference** (update `inference_classifier.py`):
   ```python
   labels_dict = {i: name for i, name in enumerate(class_names)}
   ```

---

### Performance Considerations

| Number of Classes | Typical Accuracy | Recommended Min. Samples/Class |
|-------------------|------------------|--------------------------------|
| 3 (original)      | 95-100%          | 100                            |
| 26 (A-Z)          | 85-95%           | 150                            |
| 36 (A-Z + 0-9)    | 80-90%           | 150-200                        |
| 50+ (with custom) | 70-85%           | 200+                           |

**Tips to improve accuracy with more classes:**
- Increase `dataset_size` per class (more training data = better performance).
- Collect data in varied lighting conditions.
- Ensure clear hand visibility (no occlusion).
- Try training multiple times and average results.
- Consider using a more powerful classifier (e.g., SVM, XGBoost, or a neural network).

---

### Quick Reference: Complete Workflow for Full Alphabet

```bash
# 1. Activate venv
.venv\Scripts\activate.bat

# 2. Edit collect_imgs.py (update class_names and number_of_classes)

# 3. Collect images (~1-2 hours for all 38 classes)
python collect_imgs.py

# 4. Extract features
python create_dataset.py

# 5. Delete old model and train new one
del model.p
python train_classifier.py

# 6. Run inference
python inference_classifier.py
```

### Troubleshooting Expanded Classes

**Issue: Low accuracy with many classes**
- Collect more data per class (increase `dataset_size` in `collect_imgs.py`).
- Ensure consistent lighting and background during collection.
- Check that your gestures are clearly distinct (some ASL letters look similar; e.g., M and N).

**Issue: Some classes are hard to distinguish**
- Review collected images in `./data/{class_name}/` to spot poor samples.
- Delete low-quality images manually.
- Re-collect data for that class with better consistency.

**Issue: Training is very slow**
- More classes = longer training time (expected).
- Reduce `dataset_size` slightly if needed (but at cost of accuracy).
- Consider using `n_jobs=-1` in RandomForest to use all CPU cores (already set in `train_classifier.py`).

## Performance Notes

- 100% accuracy on the training set is typical for RandomForest on small gesture datasets with well-isolated, normalized hand landmarks.
- For production use, consider:
  - Collecting more diverse data (different lighting, hand sizes, backgrounds).
  - Using cross-validation or a larger test set.
  - Trying other classifiers (SVM, Neural Networks).

## License

This project uses:
- **MediaPipe** — Apache 2.0 License
- **OpenCV** — Apache 2.0 License
- **scikit-learn** — BSD 3-Clause License

## References

- [MediaPipe Hands](https://google.github.io/mediapipe/solutions/hands.html)
- [OpenCV Documentation](https://docs.opencv.org/)
- [scikit-learn RandomForest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
