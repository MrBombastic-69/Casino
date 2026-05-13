from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.wallet import Wallet
from app.models.transaction import Transaction


def get_wallet_by_user(db: Session, user_id):
    return db.query(Wallet).filter(Wallet.user_id == user_id).first()


def get_balance(db: Session, user_id):
    wallet = get_wallet_by_user(db, user_id)

    total = db.query(
        func.coalesce(func.sum(Transaction.amount), 0)
    ).filter(
        Transaction.wallet_id == wallet.id
    ).scalar()

    return Decimal(total)


def create_transaction(
    db: Session,
    user_id,
    amount,
    transaction_type,
    reference_id=None
):
    wallet = get_wallet_by_user(db, user_id)

    transaction = Transaction(
        user_id=user_id,
        wallet_id=wallet.id,
        amount=amount,
        type=transaction_type,
        reference_id=reference_id
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction