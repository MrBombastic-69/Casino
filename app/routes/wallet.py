from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db, get_current_user
from app.services.wallet_service import get_balance
from app.models.transaction import Transaction
from app.schemas.wallet import BalanceResponse, TransactionResponse

router = APIRouter(prefix="/wallet", tags=["Wallet"])


@router.get("/balance", response_model=BalanceResponse)
def balance(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    balance = get_balance(db, current_user.id)
    return {"balance": balance}


@router.get("/transactions", response_model=list[TransactionResponse])
def transactions(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    txs = db.query(Transaction)\
        .filter(Transaction.user_id == current_user.id)\
        .order_by(Transaction.created_at.desc())\
        .all()

    return txs