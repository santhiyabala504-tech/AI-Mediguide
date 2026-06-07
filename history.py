from fastapi import APIRouter
from pydantic import BaseModel
from database import history_collection
from datetime import datetime

router = APIRouter()


# =========================
# Request Model
# =========================

class HistoryModel(BaseModel):
    email: str
    symptoms: list[str]
    predicted_disease: str


# =========================
# Save Prediction History
# =========================

@router.post("/history")
def save_history(data: HistoryModel):

    record = {
        "email": data.email,
        "symptoms": data.symptoms,
        "predicted_disease": data.predicted_disease,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history_collection.insert_one(record)

    return {
        "message": "History saved successfully"
    }


# =========================
# Get User History
# =========================

@router.get("/history/{email}")
def get_history(email: str):

    records = list(
        history_collection.find(
            {"email": email},
            {"_id": 0}
        ).sort("timestamp", -1)
    )

    return {
        "email": email,
        "total_records": len(records),
        "history": records
    }