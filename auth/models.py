"""Authentication models for DataSentry AI.

Defines a simple `User` dataclass and a `Role` enum used throughout the
project.  The model is deliberately lightweight  it is only meant for the
authentication laye and does not depend on any external ORM.
"""

from __future__ import annotations

import enum
from dataclasses import dataclass
from typing import Literal

class Role(str, enum.Enum):
    """User roles used for permission checks.

    * ``ADMIN`` – full read/write access.
    * ``ANALYST`` – read‑only access.
    """

    ADMIN = "ADMIN"
    ANALYST = "ANALYST"

@dataclass(frozen=True)
class User:
    """Simple user representation.

    Attributes
    ----------
    user_id: str
        Unique identifier for the user (e.g. username).
    role: Role
        The role assigned to the user.
    """

    user_id: str
    role: Role

# Example in‑memory user store – in a real system this would be persisted.
_USERS: dict[str, tuple[str, Role]] = {
    "admin": ("adminpass", Role.ADMIN),
    "analyst": ("analystpass", Role.ANALYST),
}
