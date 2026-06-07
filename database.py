from pymongo import MongoClient
from dotenv import load_dotenv
import os

# -------------------------
# Load environment variables
# -------------------------
load_dotenv()

# -------------------------
# MongoDB URI from .env
# -------------------------
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise Exception("MONGO_URI not found in .env file")

# -------------------------
# MongoDB Client Setup
# -------------------------
client = MongoClient(MONGO_URI)

# -------------------------
# Database
# -------------------------
db = client["mediguide"]

# -------------------------
# Collections
# -------------------------
users_collection = db["users"]
history_collection = db["history"]

# -------------------------
# Test connection (optional but useful)
# -------------------------
try:
    client.admin.command("ping")
    print("✅ MongoDB Connected Successfully")
except Exception as e:
    print("❌ MongoDB Connection Failed:", e)