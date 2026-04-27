# i need to create the following fuinctions:
# 1. create_access_token (done)
# 2. verify_access_token
# 3. get_current_user

from datetime import datetime, timedelta, timezone
import FastAPI_Python.FASTAPI_auth_jwt_service.security.jwt as jwt
from jwt.exceptions import InvalidTokenError
from ..core.settings import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except InvalidTokenError:
        raise ValueError("Invalid token")


