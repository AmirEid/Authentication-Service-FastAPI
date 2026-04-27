from fastapi import APIRouter, status, Depends, HTTPException
from typing import Annotated
from ...services.auth_service import authenticate_user
from ...schemas import Token, TokenVerification
from ...core.connection import sessionDependency
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from ...security.jwt import verify_access_token

router = APIRouter()

@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def authentication_endpoint(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], session: sessionDependency):
    return authenticate_user(form_data, session)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/verify", response_model=TokenVerification, status_code=status.HTTP_200_OK)
def verify_token_endpoint(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = verify_access_token(token)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc

    email = payload.get("sub")
    if not email:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")
    return TokenVerification(valid=True, email=email)