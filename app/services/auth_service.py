from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models.user import User
from app.models.wallet import Wallet
from app.models.profile import Profile
from app.models.user_stats import UserStats
from app.core.security import hash_password, verify_password


def create_user(db: Session, username: str, email: str, password: str):
    try:
        user = User(
            username=username,
            email=email,
            hashed_password=hash_password(password)
        )

        db.add(user)
        db.flush()  # get user.id

        # Create linked systems
        wallet = Wallet(user_id=user.id)
        profile = Profile(user_id=user.id)
        stats = UserStats(user_id=user.id)

        db.add_all([wallet, profile, stats])
        db.commit()
        db.refresh(user)

        return user
    except Exception:
        db.rollback()
        raise


def authenticate_user(db: Session, email: str, password: str):
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user
    except SQLAlchemyError:
        db.rollback()
        raise
