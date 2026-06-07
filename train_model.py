import pandas as pd
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv("dataset/Training.csv")

# Features and Target
X = df.drop("prognosis", axis=1)
y = df["prognosis"]

# ==========================
# ENCODE DISEASE NAMES
# ==========================

encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# ==========================
# TRAIN TEST SPLIT
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42
)

# ==========================
# TRAIN MODEL
# ==========================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# ==========================
# EVALUATE MODEL
# ==========================

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# ==========================
# SAVE MODEL
# ==========================

with open("models/disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("models/label_encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

print("Model Saved Successfully")
print("Files Created:")
print("models/disease_model.pkl")
print("models/label_encoder.pkl")