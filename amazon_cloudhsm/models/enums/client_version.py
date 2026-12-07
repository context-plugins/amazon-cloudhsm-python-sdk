from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientVersion(str, Enum):
    """The client version."""

    _5_1 = "5.1"
    _5_3 = "5.3"

    __str__ = str.__str__


ClientVersionOrStr: TypeAlias = Annotated[ClientVersion | str, open_enum_validator(ClientVersion)]
