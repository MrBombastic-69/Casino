import uuid
from sqlalchemy import Column, ForeignKey, DateTime, Numeric, String, Uuid
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class GameSession(Base):
    __tablename__ = "game_sessions"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(ForeignKey("users.id"))
    game_id = Column(ForeignKey("games.id"))
    bet_amount = Column(Numeric, nullable=False)
    result = Column(String, nullable=False)  # win/loss
    payout = Column(Numeric, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="game_sessions")
    game = relationship("Game", back_populates="sessions")
