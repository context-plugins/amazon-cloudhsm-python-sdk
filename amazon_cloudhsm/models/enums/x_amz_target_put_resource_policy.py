from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourcePolicy(str, Enum):
    BALDR_API_SERVICE_PUT_RESOURCE_POLICY = "BaldrApiService.PutResourcePolicy"

    __str__ = str.__str__


XAmzTargetPutResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourcePolicy | str, open_enum_validator(XAmzTargetPutResourcePolicy)
]
