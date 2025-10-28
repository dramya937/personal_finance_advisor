
# Lightweight persistence using SQLite for the sample project.
from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData, Text
from sqlalchemy.orm import sessionmaker
from app.config import settings
import os

db_path = settings.database_url.replace("sqlite:///", "")
os.makedirs(os.path.dirname(db_path), exist_ok=True)

engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
metadata = MetaData()

# Simple transactions table for demo purposes
transactions = Table(
    "transactions", metadata,
    Column("id", Integer, primary_key=True),
    Column("transaction_id", String, unique=True, index=True),
    Column("account_id", String, index=True),
    Column("raw", Text)
)

def init_db():
    metadata.create_all(engine)
