"""
auth.py (Dependencies)

This module handles authentication and authorization dependencies.
It interacts with Supabase to verify user sessions tokens (JWTs) sent in the request headers.

Usage:
    Use `get_current_user` as a dependency in your routes to protect them.

    @router.get("/protected")
    def protected_route(user: dict = Depends(get_current_user)):
        return {"user": user}
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.db.supabase import create_supabase_client

# Define the security scheme (Bearer Token)
security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Validates the Bearer token using Supabase Auth.
    Returns the user object if valid, otherwise raises 401.
    """
    token = credentials.credentials
    supabase = create_supabase_client()
    
    try:
        # Supabase Python client handles getUser by validating the session/token/user
        user = supabase.auth.get_user(token)
        if not user:
             raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return user
    except Exception as e:
        # Catch errors from Supabase client (e.g. expired token)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )
