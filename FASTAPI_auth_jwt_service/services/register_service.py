from fastapi import HTTPException, status
from sqlmodel import select
from ..models import Users
from ..schemas import UsersCreateDelete
from ..core.connection import sessionDependency
from ..security.password import hash_password

def create_user(received: UsersCreateDelete, session: sessionDependency):
    existing_user = select(Users)
    if received.email:
        existing_user = existing_user.where(Users.email == received.email)
    user = session.exec(existing_user).first()
    if user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    db_user = Users(email=received.email, password=hash_password(received.password))
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user
