from sqlmodel import SQLModel, Field
from typing import Optional

class Users(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str = Field(unique=True, index=True)
    password: str
    rol: str = Field(default="user")  # "user" o "admin"

class UserCreate(SQLModel):
    nombre: str
    email: str
    password: str
    rol: str = "user"
