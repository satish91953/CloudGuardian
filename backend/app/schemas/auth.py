"""
Authentication Pydantic schemas
"""
from pydantic import BaseModel, EmailStr, Field


class UserLogin(BaseModel):
    """User login schema"""
    username: str = Field(..., min_length=3, description="Username or email")
    password: str = Field(..., min_length=6, description="Password")


class UserRegister(BaseModel):
    """User registration schema"""
    username: str = Field(..., min_length=3, max_length=50, description="Username")
    email: EmailStr = Field(..., description="Email address")
    password: str = Field(..., min_length=6, description="Password")
    full_name: str | None = Field(None, description="Full name")


class Token(BaseModel):
    """Token response schema"""
    access_token: str
    token_type: str = "bearer"
    user: dict


class UserResponse(BaseModel):
    """User response schema"""
    id: str
    username: str
    email: str
    full_name: str | None
    is_active: bool
    is_superuser: bool

