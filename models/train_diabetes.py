import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv(
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\datasets\diabetes.csv"
)

X = df.drop("Outcome", axis=1)

y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy * 100)

joblib.dump(
    model,
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\saved_models\diabetes_model.pkl"
)

print("Diabetes Model Saved!")