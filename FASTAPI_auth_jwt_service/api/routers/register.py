from fastapi import status, APIRouter
from ...services.register_service import create_user
from ...schemas import UsersCreateDelete, UsersPublic
from ...core.connection import sessionDependency

router = APIRouter()

@router.post("", response_model=UsersPublic, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(user: UsersCreateDelete, session: sessionDependency):
    return create_user(user, session)