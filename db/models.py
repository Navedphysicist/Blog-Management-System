from sqlalchemy import Column, Integer, String
from db.database import Base

class Blog(Base):
    __tablename__ = "blogs"  # Table name in the database

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)