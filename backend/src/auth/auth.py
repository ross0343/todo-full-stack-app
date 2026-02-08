from better_automation.auth import Auth, User
from ..utils.config import settings
import os

# Initialize Better Auth with JWT plugin
auth = Auth(
    secret=settings.secret_key,
    plugins=[
        # JWT plugin configuration
    ],
    rate_limit={
        "enabled": True,
        "window": 60,  # 60 seconds
        "max_requests": 100,
    },
    account={
        "account_verification": False,
        "password": {
            "min_length": 8,
            "max_length": 128,
        },
    },
    session={
        "max_age": 60 * 60 * 24 * 7,  # 7 days in seconds
        "update_age": 60 * 60 * 24,  # Update every 24 hours
    },
    email={
        "enabled": True,
        "provider": "resend",  # or other email provider
        "from_email": "noreply@yourdomain.com",
    },
    database={
        "url": settings.database_url,
    },
)

# Create authentication endpoints
auth_router = auth.to_fastapi_router(prefix="/auth")