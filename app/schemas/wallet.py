from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime


class BalanceResponse(BaseModel):
    balance: Decimal


class TransactionResponse(BaseModel):
    id: str
    amount: Decimal
    type: str
    reference_id: str | None
    created_at: datetime

    class Config:
        from_attributes = True