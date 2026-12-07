from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeCreateClusterRequest(str, Enum):
    """The NetworkType to create a cluster with. The allowed values are IPV4 and DUALSTACK."""

    IPV4 = "IPV4"
    DUALSTACK = "DUALSTACK"

    __str__ = str.__str__


NetworkTypeCreateClusterRequestOrStr: TypeAlias = Annotated[
    NetworkTypeCreateClusterRequest | str, open_enum_validator(NetworkTypeCreateClusterRequest)
]
