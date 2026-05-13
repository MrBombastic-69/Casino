from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError, SQLAlchemyError

from app.routes import auth, wallet

from app.core.config import AUTO_CREATE_TABLES
from app.db.session import init_db

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    if AUTO_CREATE_TABLES:
        try:
            init_db()
        except SQLAlchemyError:
            logger.exception("Database initialization failed during startup")
    yield


app = FastAPI(title="Casino Backend", lifespan=lifespan)


@app.exception_handler(OperationalError)
async def operational_error_handler(request, exc):
    logger.exception("Database service is unavailable")
    return JSONResponse(
        status_code=503,
        content={"detail": "Database service is unavailable. Please try again later."},
    )


@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_error_handler(request, exc):
    logger.exception("Unhandled database error")
    return JSONResponse(
        status_code=500,
        content={"detail": "Database error. Please try again later."},
    )


app.include_router(auth.router)
app.include_router(wallet.router)
