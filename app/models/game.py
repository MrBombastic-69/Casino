from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.db.session import Base

class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    min_bet = Column(Integer, nullable=False)
    max_bet = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)

    sessions = relationship("GameSession", back_populates="game")
