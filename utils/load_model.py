import joblib

def load_model():
    model = joblib.load("iris_model.pkl")
    return model