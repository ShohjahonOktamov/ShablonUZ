from enum import Enum
from typing import Literal


class TokenType(str, Enum):
    ACCESS: Literal["access"] = "access"
    REFRESH: Literal["refresh"] = "refresh"
