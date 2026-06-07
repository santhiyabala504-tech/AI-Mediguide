from fastapi import APIRouter
from pydantic import BaseModel
from database import history_collection
from datetime import datetime
import pandas as pd
import pickle

# ==========================
# Router
# ==========================

router = APIRouter()

# ==========================
# Load Dataset
# ==========================

DATA_PATH = "dataset/Training.csv"

df = pd.read_csv(DATA_PATH)

feature_columns = df.columns[:-1]

# ==========================
# Load Model & Encoder
# ==========================

MODEL_PATH = "models/disease_model.pkl"
ENCODER_PATH = "models/label_encoder.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(ENCODER_PATH, "rb") as f:
    encoder = pickle.load(f)

# ==========================
# Request Model
# ==========================

class PredictionRequest(BaseModel):
    email: str
    symptoms: list[str]

# ==========================
# Predict Disease
# ==========================

@router.post("/predict")
def predict(request: PredictionRequest):

    try:

        input_vector = [0] * len(feature_columns)

        for symptom in request.symptoms:

            if symptom in feature_columns:

                idx = list(feature_columns).index(symptom)

                input_vector[idx] = 1

        prediction = model.predict([input_vector])

        disease = encoder.inverse_transform(prediction)

        predicted_disease = disease[0]

        # ==========================
        # Save History Automatically
        # ==========================

        history_collection.insert_one({
            "email": request.email,
            "symptoms": request.symptoms,
            "predicted_disease": predicted_disease,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        return {
            "email": request.email,
            "predicted_disease": predicted_disease,
            "message": "Prediction successful"
        }

    except Exception as e:

        return {
            "error": str(e)
        }