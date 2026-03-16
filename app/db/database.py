from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError
from contextlib import contextmanager

from app.core.config import settings
from app.core.logger import logger


# CREATE BASE CLASS FOR ALL MODELS
Base = declarative_base()


try:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
        echo=False,
    )

    logger.info("Database engine initialized successfully.")

except Exception:
    logger.exception("Failed to initialize database engine.")
    raise


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    """
    FastAPI dependency for DB sessions
    """
    db = SessionLocal()
    try:
        yield db
    except SQLAlchemyError:
        logger.exception("Database session error occurred.")
        db.rollback()
        raise
    finally:
        db.close()


@contextmanager
def db_session():
    """
    Context manager for background jobs or scripts
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except SQLAlchemyError:
        logger.exception("Database transaction failed.")
        db.rollback()
        raise
    finally:
        db.close()