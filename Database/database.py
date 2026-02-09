from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_NAME = "mydb"
DATABASE_URL = "mysql+pymysql://root:%23Raksha%40123@localhost:3306"

engine = create_engine(DATABASE_URL, echo=True)

Base = declarative_base()   # 🔥 SINGLE SOURCE OF TRUTH

SessionLocal = sessionmaker(bind=engine)

# Optional: create database if not exists
try:
    with engine.connect() as connection:
        connection.execute(text(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}"))
except Exception as e:
    print("DB init failed:", e)
