"""
Database configuration for GoalQuest.

Connects to Supabase PostgreSQL database and provides database instance
for agent sessions and conversation history.
"""
import os
from agno.db.postgres import PostgresDb
from dotenv import load_dotenv

# Load environment variables
BASEDIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))


def get_database() -> PostgresDb:
    """
    Get database connection to Supabase.
    
    Returns a PostgresDb instance configured for Supabase.
    Each goal will use a unique session_id to maintain conversation history.
    """
    SUPABASE_PROJECT = os.getenv("SUPABASE_PROJECT")
    SUPABASE_PASSWORD = os.getenv("SUPABASE_PASSWORD")
    
    if not SUPABASE_PROJECT or not SUPABASE_PASSWORD:
        raise ValueError(
            "Missing Supabase configuration. Set SUPABASE_PROJECT and SUPABASE_PASSWORD in .env file"
        )
    
    SUPABASE_DB_URL = (
        f"postgresql://postgres:{SUPABASE_PASSWORD}@db.{SUPABASE_PROJECT}:5432/postgres"
    )
    
    # Setup the Supabase database
    db = PostgresDb(db_url=SUPABASE_DB_URL)
    
    return db


# Global database instance
_db_instance = None


def get_db_instance() -> PostgresDb:
    """Get or create the global database instance."""
    global _db_instance
    if _db_instance is None:
        _db_instance = get_database()
    return _db_instance


