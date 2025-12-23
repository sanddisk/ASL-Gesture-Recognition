# Quick Start: Expanding Your Dataset

## TL;DR: Expand to Full Alphabet in 3 Steps

```bash
# Step 1: Configure (choose preset or custom)
python setup_expanded_dataset.py
# → Choose option 2 (Full Alphabet: A-Z)

# Step 2: Collect images (~50 minutes for 26 classes)
python collect_imgs_expanded.py

# Step 3: Create dataset + train + infer
python create_dataset_expanded.py
python train_classifier.py
python inference_classifier_expanded.py
```

---

## Configuration Options

| Command | Result | Classes | Time |
|---------|--------|---------|------|
| `setup_expanded_dataset.py` → 1 | Original | 0,1,2 | ~5 min |
| `setup_expanded_dataset.py` → 2 | Alphabet | A-Z | ~1 hour |
| `setup_expanded_dataset.py` → 3 | Alphabet+Numbers | A-Z,0-9 | ~1.5 hours |
| `setup_expanded_dataset.py` → 4 | Full Pack | A-Z,0-9,+customs | ~2 hours |
| `setup_expanded_dataset.py` → 5 | Custom | Your choice | Varies |

---

## Full Workflow Cheat Sheet

```bash
# SETUP
.venv\Scripts\activate.bat
python setup_expanded_dataset.py

# COLLECT
python collect_imgs_expanded.py

# PROCESS & TRAIN
python create_dataset_expanded.py
python train_classifier.py

# TEST
python inference_classifier_expanded.py
```

---

## Files Created

- ✅ `config_manager.py` — Config reader/writer
- ✅ `setup_expanded_dataset.py` — Interactive wizard
- ✅ `collect_imgs_expanded.py` — Smart data collection
- ✅ `create_dataset_expanded.py` — Smart feature extraction
- ✅ `inference_classifier_expanded.py` — Smart inference
- ✅ `config.json` — Your configuration (auto-created)
- ✅ `HELPER_SCRIPTS_GUIDE.md` — Full documentation

---

## Why These Scripts?

✅ **No editing original files** — Safe, reversible
✅ **Switch configs instantly** — No re-collection needed (if just changing labels)
✅ **Beginner-friendly** — No Python editing required
✅ **Fallback ready** — Original scripts always available

---

## Common Tasks

### Switch from 3 classes to Alphabet (A-Z)
```bash
python setup_expanded_dataset.py
# Choose: 2
python collect_imgs_expanded.py
python create_dataset_expanded.py
del model.p
python train_classifier.py
python inference_classifier_expanded.py
```

### Add custom gestures
```bash
python setup_expanded_dataset.py
# Choose: 5
# Enter: A-Z,0-9,MY_GESTURE_1,MY_GESTURE_2
python collect_imgs_expanded.py
python create_dataset_expanded.py
python train_classifier.py
python inference_classifier_expanded.py
```

### View current config
```bash
python setup_expanded_dataset.py
# Choose: 6
```

### Reset to defaults
```bash
python setup_expanded_dataset.py
# Choose: 7
```

---

## Troubleshooting

**"Can't find config.json"**  
→ Run `python setup_expanded_dataset.py` to create it

**"No camera found"**  
→ Check camera is connected and not in use (close Zoom, Teams, etc.)

**"Low accuracy"**  
→ Collect more images per class (increase in setup wizard)

**"Confused, want original setup back"**  
→ Keep using original scripts: `collect_imgs.py`, `create_dataset.py`, `inference_classifier.py`

---

## More Info

See `HELPER_SCRIPTS_GUIDE.md` for complete documentation.
