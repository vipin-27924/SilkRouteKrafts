from fastapi import APIRouter, HTTPException
from config import client, db

router = APIRouter()

@router.post("/create-order")
async def create_order(amount: int, user_id: str):
    # Razorpay expects amount in paise (e.g., Rs 500 = 50000 paise)
    data = {
        "amount": amount * 100, 
        "currency": "INR",
        "receipt": f"receipt_{user_id}"
    }
    
    try:
        # 1. Create Order in Razorpay
        razorpay_order = client.order.create(data=data)
        
        # 2. Save "created" state in MongoDB
        db.transactions.insert_one({
            "user_id": user_id,
            "razorpay_order_id": razorpay_order['id'],
            "amount": amount,
            "status": "created"
        })
        
        return razorpay_order # Send this to your Frontend
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))