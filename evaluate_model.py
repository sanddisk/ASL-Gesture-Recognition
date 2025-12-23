"""
Evaluation script for ASL project.

- Loads `data.pickle` and `model.p`.
- Computes confusion matrix and classification report.
- Saves `confusion_matrix.csv` and `per_class_metrics.csv`.
- Prints a human-readable summary and top confusions.

Usage:
    .venv\Scripts\python.exe evaluate_model.py

"""
import os
import pickle
import numpy as np
from config_manager import load_config
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score


def save_csv(path, header, rows):
    try:
        import csv
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if header:
                writer.writerow(header)
            for r in rows:
                writer.writerow(r)
        return True
    except Exception as e:
        print(f"Could not save CSV {path}: {e}")
        return False


def main():
    cwd = os.getcwd()
    print('\n=== MODEL EVALUATION ===\n')

    # Load config
    config = load_config()
    class_names = config.get('class_names', [])
    n_classes = len(class_names)

    # Load data.pickle
    data_path = os.path.join(cwd, 'data.pickle')
    if not os.path.exists(data_path):
        print(f'✗ data.pickle not found at {data_path}. Run create_dataset_expanded.py first.')
        return

    with open(data_path, 'rb') as f:
        data_dict = pickle.load(f)

    X = np.asarray(data_dict.get('data', []))
    y_true = np.asarray(data_dict.get('labels', []))

    if X.size == 0 or y_true.size == 0:
        print('✗ No data found in data.pickle. Check your dataset.')
        return

    print(f'Loaded dataset: {len(X)} samples, {len(set(y_true))} unique labels (expected {n_classes}).')

    # Load model
    model_path = os.path.join(cwd, 'model.p')
    if not os.path.exists(model_path):
        print(f'✗ model.p not found at {model_path}. Train model first.')
        return

    with open(model_path, 'rb') as f:
        model_dict = pickle.load(f)
    model = model_dict.get('model')
    if model is None:
        print('✗ model.p does not contain a model object.')
        return

    # Predict
    print('\nRunning predictions on full dataset...')
    try:
        y_pred = model.predict(X)
    except Exception as e:
        print(f'✗ Error during prediction: {e}')
        return

    # Ensure integer arrays
    y_true = np.array(y_true, dtype=int)
    y_pred = np.array(y_pred, dtype=int)

    # Overall accuracy
    overall_acc = accuracy_score(y_true, y_pred)
    print(f'Overall accuracy: {overall_acc*100:.2f}%')

    # Classification report
    print('\nClassification Report:')
    try:
        report = classification_report(y_true, y_pred, target_names=class_names, zero_division=0)
        print(report)
    except Exception:
        print('Could not generate classification report (mismatch in number of classes).')

    # Confusion matrix
    labels_range = list(range(n_classes))
    try:
        cm = confusion_matrix(y_true, y_pred, labels=labels_range)
    except Exception as e:
        print(f'Could not compute confusion matrix: {e}')
        return

    # Save confusion matrix CSV
    cm_csv = 'confusion_matrix.csv'
    header = [''] + class_names
    rows = []
    for i, row in enumerate(cm):
        rows.append([class_names[i]] + list(map(int, row.tolist())))
    saved = save_csv(cm_csv, header, rows)
    if saved:
        print(f'Confusion matrix saved to {cm_csv}')

    # Per-class metrics (accuracy per class = TP / total samples for class)
    pcm_csv = 'per_class_metrics.csv'
    pcm_rows = []
    pcm_header = ['class', 'index', 'samples', 'true_positives', 'accuracy']
    for i in range(n_classes):
        total = int(cm[i].sum())
        tp = int(cm[i][i])
        acc = (tp / total) if total > 0 else 0.0
        pcm_rows.append([class_names[i], i, total, tp, f'{acc:.4f}'])
    save_csv(pcm_csv, pcm_header, pcm_rows)
    print(f'Per-class metrics saved to {pcm_csv}')

    # Print worst-performing classes (lowest per-class accuracy)
    sorted_by_acc = sorted(pcm_rows, key=lambda r: float(r[4]))
    print('\nWorst-performing classes (by per-class accuracy):')
    for class_name, idx, total, tp, acc in sorted_by_acc[:10]:
        print(f'  {class_name} (idx {idx}) — samples: {total}, TP: {tp}, acc: {float(acc)*100:.2f}%')

    # Top confusions (off-diagonal highest counts)
    print('\nTop off-diagonal confusions:')
    confusions = []
    for i in range(n_classes):
        for j in range(n_classes):
            if i == j:
                continue
            count = int(cm[i][j])
            if count > 0:
                confusions.append((count, class_names[i], class_names[j]))
    confusions.sort(reverse=True)
    for count, true_c, pred_c in confusions[:15]:
        print(f'  {true_c} → {pred_c}: {count} times')

    print('\nEvaluation complete.')


if __name__ == '__main__':
    main()
