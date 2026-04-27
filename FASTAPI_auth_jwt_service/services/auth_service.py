from fastapi import HTTPException, status, Depends
from typing import Annotated
from sqlmodel import select
from ..models import Users
from ..schemas import UserAuthentication, Token
from ..core.connection import sessionDependency
from ..security.password import verify_password
from fastapi.security import OAuth2PasswordRequestForm
from ..security.jwt import create_access_token

def verify_email_password(received: UserAuthentication, session: sessionDependency):
    db = select(Users)
    db = db.where(Users.email == received.email)
    user = session.exec(db).first()
    if not user or not verify_password(received.password, user.password):
        return None
    return user

def authenticate_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], session: sessionDependency):
    user = verify_email_password(
        UserAuthentication(email=form_data.username, password=form_data.password),
        session
    )
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    access_token = create_access_token(data={"sub": user.email})
    return Token(access_token=access_token, token_type="access")