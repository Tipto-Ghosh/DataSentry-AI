"""Authentication middleware for FastAPI.

The middleware extracts a ``Authorization: Bearer <token>`` header, verifies the token
using :func:`auth.auth_service.verify_token`, and stores the resulting ``User``
object on ``request.state.user``.  Down‑stream routes can access
``request.state.user`` to enforce role‑based checks.

If the header is missing or the token is invalid, ``request.state.user`` is set to
``None`` and a ``401 Unauthorized`` response is raised by the downstream route.
"""

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from .auth_service import verify_token


class AuthMiddleware(BaseHTTPMiddleware):
    """FastAPI middleware that attaches the authenticated ``User`` to the request.

    It does **not** abort the request – it simply makes ``request.state.user``
    ``None`` when authentication fails.  Routes should explicitly check the
    attribute and raise ``401`` if required.
    """

    async def dispatch(self, request: Request, call_next):
        token = None
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.lower().startswith("bearer "):
            token = auth_header[7:].strip()
        user = verify_token(token) if token else None
        request.state.user = user
        response = await call_next(request)
        # Optionally inject user info for debugging (could be removed later)
        if user:
            response.headers["X-User-Id"] = user.user_id
            response.headers["X-User-Role"] = user.role.value
        return response

# Helper for route functions
def require_user(request: Request):
    """Utility to enforce that a user is present.

    Raises a ``JSONResponse`` with status 401 if ``request.state.user`` is ``None``.
    """
    if not getattr(request.state, "user", None):
        raise JSONResponse(status_code=401, content={"detail": "Unauthenticated"})
    return request.state.user
