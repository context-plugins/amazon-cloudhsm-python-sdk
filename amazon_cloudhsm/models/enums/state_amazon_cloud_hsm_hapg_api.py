from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonCloudHsmHapgApi(str, Enum):
    """The state of the high-availability partition group."""

    READY = "READY"
    UPDATING = "UPDATING"
    DEGRADED = "DEGRADED"

    __str__ = str.__str__


StateAmazonCloudHsmHapgApiOrStr: TypeAlias = Annotated[
    StateAmazonCloudHsmHapgApi | str, open_enum_validator(StateAmazonCloudHsmHapgApi)
]
