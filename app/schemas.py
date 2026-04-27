from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, Field, constr, conint


class ErrorResponse(BaseModel):
    error: str
    detail: str


class ValidatedUser(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class UserIn(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    age: int = Field(ge=0, le=150)


class UserOut(UserIn):
    id: int

