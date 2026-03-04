"""
FastAPI dependencies
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from app.core.security import decode_access_token

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> Optional[dict]:
    """
    Get current authenticated user from JWT token
    For now, returns None (no auth required in MVP)
    TODO: Implement proper authentication
    """
    # token = credentials.credentials
    # payload = decode_access_token(token)
    # if payload is None:
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="Invalid authentication credentials"
    #     )
    # return payload
    return None  # No auth for MVP

