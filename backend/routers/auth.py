from fastapi import APIRouter
from models.user import UserSignup

router = APIRouter()

@router.post("/signup")
async def signup(user: UserSignup):
    # Logic to hash password and save to MongoDB
    return {"message": "User created"}