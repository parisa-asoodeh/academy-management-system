from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "Akademi.db"

engine = create_engine(f"sqlite:///{DATABASE_PATH}")

SessionLocal = sessionmaker(bind=engine)