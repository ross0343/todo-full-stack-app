from fastapi import HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Optional
import uuid

from ..utils.config import settings
from ..models.models import User
from ..database.database import get_session


class JWTBearer(HTTPBearer):
    """
    Custom JWT Bearer authentication middleware that verifies tokens
    and ensures the user_id in the URL matches the user_id in the token.
    """

    def __init__(self, auto_error: bool = True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        # Extract credentials
        credentials: HTTPAuthorizationCredentials = await super().__call__(request)

        if credentials:
            if not credentials.credentials:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid authentication credentials",
                    headers={"WWW-Authenticate": "Bearer"},
                )

            # Verify token
            token_data = self.verify_jwt_token(credentials.credentials)

            if token_data is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid or expired token",
                    headers={"WWW-Authenticate": "Bearer"},
                )

            # Extract user_id from token
            user_id = token_data.get("sub")

            # Check if the user_id in the token matches the user_id in the URL path
            path_user_id = request.path_params.get("user_id")
            if path_user_id and user_id != path_user_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Access forbidden: token user_id does not match URL user_id"
                )

            return user_id
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )

    def verify_jwt_token(self, token: str) -> Optional[dict]:
        """
        Verify JWT token and return the payload if valid.
        """
        try:
            payload = jwt.decode(
                token,
                settings.secret_key,
                algorithms=[settings.jwt_algorithm]
            )
            return payload
        except JWTError:
            return None


def verify_user_owns_resource(token_user_id: str, resource_user_id: str) -> bool:
    """
    Verify that the user identified by token_user_id owns the resource
    identified by resource_user_id.
    """
    return token_user_id == resource_user_id