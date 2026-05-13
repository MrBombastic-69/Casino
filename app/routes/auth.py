import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError
from sqlalchemy.orm import Session
from app.schemas.auth import RegisterRequest, LoginRequest, TokenResponse
from app.services.auth_service import create_user, authenticate_user
from app.core.security import create_access_token
from app.core.dependencies import get_db
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Auth"])
logger = logging.getLogger(__name__)


def database_unavailable_error():
    return HTTPException(
        status_code=503,
        detail="Database service is unavailable. Please try again later.",
    )


def database_error():
    return HTTPException(
        status_code=500,
        detail="Database error. Please try again later.",
    )


@router.post("/register", response_model=TokenResponse)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    try:
        existing_email = db.query(User).filter_by(email=data.email).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already registered")

        existing_username = db.query(User).filter_by(username=data.username).first()
        if existing_username:
            raise HTTPException(status_code=400, detail="Username already registered")

        user = create_user(db, data.username, data.email, data.password)

        token = create_access_token({"sub": str(user.id)})
        return {"access_token": token}
    except HTTPException:
        raise
    except IntegrityError:
        db.rollback()
        logger.exception("Registration failed because of a unique constraint")
        raise HTTPException(status_code=400, detail="Email or username already registered")
    except OperationalError:
        db.rollback()
        logger.exception("Registration failed because the database is unavailable")
        raise database_unavailable_error()
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Registration failed because of a database error")
        raise database_error()
    except Exception:
        db.rollback()
        logger.exception("Registration failed unexpectedly")
        raise HTTPException(status_code=500, detail="Registration failed. Please try again later.")


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    try:
        user = authenticate_user(db, data.email, data.password)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        token = create_access_token({"sub": str(user.id)})
        return {"access_token": token}
    except HTTPException:
        raise
    except OperationalError:
        db.rollback()
        logger.exception("Login failed because the database is unavailable")
        raise database_unavailable_error()
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Login failed because of a database error")
        raise database_error()
    except Exception:
        db.rollback()
        logger.exception("Login failed unexpectedly")
        raise HTTPException(status_code=500, detail="Login failed. Please try again later.")
