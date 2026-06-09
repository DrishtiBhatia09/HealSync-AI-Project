import joblib

model = joblib.load("saved_models/diabetes_model.pkl")

def predict_diabetes(data):

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    return prediction, round(probability * 100, 2)