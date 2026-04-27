from sqlmodel import SQLModel, Field

class UsersBase(SQLModel):
    email: str = Field(index=True)

class Users(UsersBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    password: str = Field(default="")
    access_token: str | None = Field(default=None)

# additional table models can be added here
# using the concept of relationships if needed in the future
# like if there will be different user roles or profiles for the same user account.
# for now we will just keep it simple as it is.