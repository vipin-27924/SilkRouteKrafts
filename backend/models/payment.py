from pydantic import BaseModel
from datetime import datetime

class Transaction(BaseModel):
    user_id: str
    stripe_checkout_id: str
    amount: int
    currency: str = "usd"
    status: str = "pending"  # pending, completed, failed
    created_at: datetime = datetime.utcnow()