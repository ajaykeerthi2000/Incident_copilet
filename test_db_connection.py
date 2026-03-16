import sys
from sqlalchemy import text

# Import database components
from app.db.database import engine, SessionLocal
from app.core.logger import logger

def test_connection():
    """Test database connection"""
    try:
        # Test 1: Check if engine is created
        logger.info("Testing database connection...")
        
        # Test 2: Try to connect and execute a simple query
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            logger.info("✓ Database connection successful!")
            logger.info(f"Query result: {result.fetchone()}")
        
        # Test 3: Test session creation
        db = SessionLocal()
        logger.info("✓ Database session created successfully!")
        db.close()
        
        logger.info("\n✅ All database tests passed!")
        return True
        
    except Exception as e:
        logger.exception(f"❌ Database connection failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
