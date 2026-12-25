from sklearn.tree import DecisionTreeClassifier
import numpy as np
def train_model():
    X_train = [
        [0, 0, 0, 0],  # Safe URL(google.com)
        [0, 0, 0, 0], # Safe URL(facebook.com)
        [1, 0, 1, 1],  # Suspicious URL (long, has symbols, http)
        [1, 1, 1, 1],  # Suspicious URL (has IP)
        [0, 1, 0, 1],  # Suspicious URL
        [1, 0, 1, 0]   # Suspicious URL
    ]
    y_train = [0, 0, 1, 1, 1, 1]
    model = DecisionTreeClassifier()
    model.fit(X_train, y_train)
    return model
def predict_with_ml(url_features):
    model = train_model()
    prediction = model.predict([url_features])
    return prediction[0] == 1 
