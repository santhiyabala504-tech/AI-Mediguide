from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from auth import router as auth_router
from predict import router as predict_router
from history import router as history_router

# -------------------------
# App initialization
# -------------------------
app = FastAPI(title="MediGuide API")

# -------------------------
# CORS (Frontend connection)
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # for development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Include routers
# -------------------------
app.include_router(auth_router)
app.include_router(predict_router)
app.include_router(history_router)

# -------------------------
# Home route
# -------------------------
@app.get("/")
def home():
    return {
        "message": "MediGuide API Running"
    }