from sqlalchemy import Column, Integer, String
from Database.database import Base   # ✅ USE SAME BASE

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(128), nullable=False)
