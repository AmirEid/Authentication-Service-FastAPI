from fastapi import APIRouter, status
from ...services.account_service import delete_user, update_user
from ...schemas import UsersCreateDelete, UsersPublic, UsersUpdate
from ...core.connection import sessionDependency

router = APIRouter()

# this is fine, check later. it will be user for internal calls with other services, no need for jwt token
# it will be called by user id or email from other services internally
# since it is internal, no need to check password, or the use of schemas
# maybe later get the user by jwt utils get current user
@router.delete("/{user_id}", status_code=status.HTTP_200_OK, response_model=dict)
def delete_user_endpoint(user_id: int, account: UsersCreateDelete, session: sessionDependency):
    return delete_user(user_id, account.password,session)

@router.patch("/{user_id}", response_model=UsersPublic, status_code=status.HTTP_200_OK)
def update_user_endpoint(user_id: int, session: sessionDependency, user: UsersUpdate):
    return update_user(user_id, session, user)
