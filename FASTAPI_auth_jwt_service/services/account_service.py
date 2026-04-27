from fastapi import HTTPException, status
from sqlmodel import select
from ..models import Users
from ..schemas import UsersUpdate, UserAuthentication
from ..core.connection import sessionDependency
from ..security.password import hash_password, verify_password

# use the jwt token to identify the user
def delete_user(user_id: int, password:str, session: sessionDependency):
    user = session.get(Users, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if not verify_password(password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong password")
    session.delete(user)
    session.commit()
    return {"ok": True}

ALLOWED_UNIQUE_FIELDS = {
    "email": Users.email,
}

def ensure_uniquness_helper(user_id: int, session: sessionDependency, field: str, value: str):
    field_attr = ALLOWED_UNIQUE_FIELDS.get(field)
    if not field_attr:
        raise HTTPException(status_code=400, detail="Invalid field")
    existing_user = select(Users).where(Users.id != user_id, field_attr == value)
    if session.exec(existing_user).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"{field.capitalize()} already taken")


def update_user(
    user_id: int,
    session: sessionDependency,
    user: UsersUpdate):
    user_db = session.get(Users, user_id)
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user.email:
        ensure_uniquness_helper(user_id, session, "email", user.email)
    if user.password:
        user.password = hash_password(user.password)    
    user_data = user.model_dump(exclude_unset=True)
    user_db.sqlmodel_update(user_data)
    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db
