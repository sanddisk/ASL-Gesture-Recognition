import pickle
import sys

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

try:
    data_dict = pickle.load(open('./data.pickle', 'rb'))
    
    data = np.asarray(data_dict['data'])
    labels = np.asarray(data_dict['labels'])
    
    print(f'Loaded {len(data)} samples with {len(set(labels))} classes', flush=True)
    
    x_train, x_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, shuffle=True, stratify=labels)
    
    print('Training RandomForest classifier...', flush=True)
    model = RandomForestClassifier()
    model.fit(x_train, y_train)
    
    y_predict = model.predict(x_test)
    score = accuracy_score(y_predict, y_test)
    
    accuracy_str = '{}% of samples were classified correctly !'.format(score * 100)
    print(accuracy_str, flush=True)
    
    with open('model.p', 'wb') as f:
        pickle.dump({'model': model}, f)
    print('Model saved to model.p', flush=True)
    sys.stdout.flush()
except Exception as e:
    print(f'Error during training: {e}', flush=True)
    import traceback
    traceback.print_exc()
    sys.exit(1)