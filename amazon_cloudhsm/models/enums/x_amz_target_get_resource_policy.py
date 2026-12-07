from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourcePolicy(str, Enum):
    BALDR_API_SERVICE_GET_RESOURCE_POLICY = "BaldrApiService.GetResourcePolicy"

    __str__ = str.__str__


XAmzTargetGetResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourcePolicy | str, open_enum_validator(XAmzTargetGetResourcePolicy)
]
