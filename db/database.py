from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1️⃣ Database URL - where your database will be stored
SQLALCHEMY_DATABASE_URL = "sqlite:///./blog_app.db"

# 2️⃣ Create database engine - connects Python to the database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3️⃣ Create session - used to talk to the database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4️⃣ Base class - will be used later for creating tables
Base = declarative_base()

# 5️⃣ Database session dependency - used inside routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
