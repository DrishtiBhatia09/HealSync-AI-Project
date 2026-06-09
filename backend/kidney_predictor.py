import joblib

model = joblib.load(
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\saved_models\kidney_model.pkl"
)

def predict_kidney(data):

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    return prediction, round(probability * 100, 2)