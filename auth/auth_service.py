"""Authentication service for DataSentry AI.

Provides a very simple login function that validates a username/password
against the in‑memory `_USERS` store defined in ``auth.models`` and returns a
token encoding the ``user_id`` and ``role``.  The token format is a plain
base64 string ``user_id:role`` – this is sufficient for the prototype and
avoids pulling in external JWT libraries.
"""

import base64
from typing import Optional

from .models import _USERS, Role, User


def _encode_token(user_id: str, role: Role) -> str:
    """Encode ``user_id`` and ``role`` into a token.

    The token is ``base64.urlsafe_b64encode(f"{user_id}:{role.name}".encode())``
    decoded to a UTF‑8 string.
    """
    raw = f"{user_id}:{role.name}".encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("utf-8")


def _decode_token(token: str) -> Optional[User]:
    """Decode a token back into a :class:`User`.

    Returns ``None`` if the token cannot be decoded or the role is unknown.
    """
    try:
        raw = base64.urlsafe_b64decode(token.encode("utf-8"))
        user_id, role_str = raw.decode("utf-8").split(":", 1)
        role = Role[role_str]
        return User(user_id=user_id, role=role)
    except Exception:
        return None


def login(username: str, password: str) -> Optional[str]:
    """Validate credentials and return an authentication token.

    Parameters
    ----------
    username: str
        User name (key in the in‑memory store).
    password: str
        Plain‑text password.

    Returns
    -------
    str | None
        Base64 token on success, ``None`` on failure.
    """
    entry = _USERS.get(username)
    if not entry:
        return None
    stored_pw, role = entry
    if password != stored_pw:
        return None
    return _encode_token(username, role)


def verify_token(token: str) -> Optional[User]:
    """Validate a token and return the wrapped :class:`User`.

    This is a thin wrapper around :func:`_decode_token` and exists so the rest
    of the codebase imports a single public function.
    """
    return _decode_token(token)
