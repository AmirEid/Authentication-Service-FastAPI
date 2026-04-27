from pathlib import Path
from typing import Annotated
from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine
from sqlalchemy import text

BASE_DIR = Path(__file__).resolve().parent.parent
sqlite_file_name = str(BASE_DIR / "database" / "database.db")
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
    with engine.begin() as conn:
        columns = conn.execute(text("PRAGMA table_info(users);")).fetchall()
        column_names = {column[1] for column in columns}
        if "access_token" not in column_names:
            conn.execute(text("ALTER TABLE users ADD COLUMN access_token VARCHAR"))

def get_session():
    with Session(engine) as session:
        yield session

sessionDependency = Annotated[Session, Depends(get_session)]