from typing import Optional
from .models import UsersBase
from pydantic import BaseModel, model_validator
from fastapi import HTTPException, status

class UsersPublic(UsersBase):
    id: int

class UsersCreateDelete(UsersBase):
    password: str

    @model_validator(mode='after')
    def validate_email(self):
        if not self.email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email must be provided")
        return self

class UsersUpdate(UsersBase):
    email: Optional [str] = None
    password: Optional[str] = None

class UserAuthentication(UsersBase):
    email: str = None
    password: str = None

    @model_validator(mode='after')
    def validate_email(self):
        if not self.email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email must be provided")
        return self
    
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenVerification(BaseModel):
    valid: bool
    email: str

class TokenData(BaseModel):
    email: str | None = None