import uuid
from sqlalchemy import Column, ForeignKey, DateTime, Numeric, String, Uuid
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(ForeignKey("users.id"), nullable=False)
    wallet_id = Column(ForeignKey("wallets.id"), nullable=False)

    amount = Column(Numeric(12, 2), nullable=False)

    type = Column(String, nullable=False)
    # examples:
    # "deposit"
    # "bet"
    # "win"
    # "reward"

    reference_id = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="transactions")
    wallet = relationship("Wallet", back_populates="transactions")
