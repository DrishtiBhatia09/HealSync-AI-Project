import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# LOAD DATASET
df = pd.read_csv(
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\datasets\heart.csv"
)

# FEATURES & TARGET
X = df.drop("target", axis=1)

y = df["target"]

# SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# MODEL
model = RandomForestClassifier()

# TRAIN
model.fit(X_train, y_train)

# PREDICTIONS
predictions = model.predict(X_test)

# ACCURACY
accuracy = accuracy_score(y_test, predictions)

print("Heart Disease Model Accuracy:", accuracy * 100)

# SAVE MODEL
joblib.dump(
    model,
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\saved_models\heart_model.pkl"
)

print("Heart Model Saved Successfully!")