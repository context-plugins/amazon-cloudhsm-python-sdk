from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeCreateClusterRequest(str, Enum):
    """The mode to use in the cluster. The allowed values are FIPS and NON_FIPS."""

    FIPS = "FIPS"
    NON_FIPS = "NON_FIPS"

    __str__ = str.__str__


ModeCreateClusterRequestOrStr: TypeAlias = Annotated[
    ModeCreateClusterRequest | str, open_enum_validator(ModeCreateClusterRequest)
]
