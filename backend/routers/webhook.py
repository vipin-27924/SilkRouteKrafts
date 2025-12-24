from fastapi import APIRouter, Request, Header
from config import client, db

router = APIRouter()

@router.post("/verify-payment")
async def verify_payment(data: dict):
    # Data should contain: razorpay_order_id, razorpay_payment_id, razorpay_signature
    try:
        # This utility checks if the signature matches your Secret Key
        client.utility.verify_payment_signature(data)
        
        # Update your DB to "paid"
        db.transactions.update_one(
            {"razorpay_order_id": data['razorpay_order_id']},
            {"$set": {"status": "paid", "payment_id": data['razorpay_payment_id']}}
        )
        return {"status": "Payment Verified"}
    except Exception:
        return {"status": "Verification Failed"}