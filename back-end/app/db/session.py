from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

# SQLite database file create aagum (sql_app.db nu name-la)
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Ithu thaan namma 'SessionLocal'
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)