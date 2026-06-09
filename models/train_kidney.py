import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import joblib

# LOAD DATASET
df = pd.read_csv(
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\datasets\kidney.csv"
)

# REMOVE ID COLUMN
if 'id' in df.columns:
    df.drop('id', axis=1, inplace=True)

# HANDLE MISSING VALUES
df.fillna(method='ffill', inplace=True)

# ENCODE TEXT COLUMNS
encoder = LabelEncoder()

for column in df.columns:

    if df[column].dtype == 'object':

        df[column] = encoder.fit_transform(
            df[column].astype(str)
        )

# SELECT ONLY 11 FEATURES
selected_features = [
    'age',
    'bp',
    'sg',
    'al',
    'su',
    'bgr',
    'bu',
    'sc',
    'sod',
    'pot',
    'hemo'
]

X = df[selected_features]

y = df['classification']

# SPLIT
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

# PREDICT
predictions = model.predict(X_test)

# ACCURACY
accuracy = accuracy_score(y_test, predictions)

print("Kidney Accuracy:", accuracy * 100)

# SAVE MODEL
joblib.dump(
    model,
    r"C:\Users\sakshi bhatia\OneDrive\Desktop\HealSyncAI\saved_models\kidney_model.pkl"
)

print("Kidney Model Saved Successfully!")