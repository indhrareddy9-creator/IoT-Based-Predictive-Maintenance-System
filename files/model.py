
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier

class FailurePredictor:
    def __init__(self):
        try:
            self.model = joblib.load('model.pkl')
        except:
            # create dummy model
            X = np.random.rand(50,4)
            y = (X.sum(axis=1) > 2).astype(int)
            self.model = RandomForestClassifier().fit(X,y)
            joblib.dump(self.model,'model.pkl')

    def predict_failure(self, features):
        arr = np.array(features).reshape(1,-1)
        return self.model.predict_proba(arr)[0][1]
