from fastapi import APIRouter
from database import users_collection
from models import UserRegister, UserLogin
import bcrypt

router = APIRouter()


# =========================
# REGISTER
# =========================
@router.post("/register")
def register(user: UserRegister):

    existing_user = users_collection.find_one(
        {"email": user.email}
    )

    if existing_user:
        return {
            "message": "Email already exists"
        }

    hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    user_data = {
        "name": user.name,
        "email": user.email,
        "password": hashed_password
    }

    users_collection.insert_one(user_data)

    return {
        "message": "User registered successfully"
    }


# =========================
# LOGIN
# =========================
@router.post("/login")
def login(user: UserLogin):

    db_user = users_collection.find_one(
        {"email": user.email}
    )

    if not db_user:
        return {
            "message": "User not found"
        }

    stored_password = db_user["password"]

    password_match = bcrypt.checkpw(
        user.password.encode("utf-8"),
        stored_password.encode("utf-8")
    )

    if password_match:
        return {
            "message": "Login Successful",
            "user": {
                "name": db_user["name"],
                "email": db_user["email"]
            }
        }

    return {
        "message": "Invalid Password"
    }