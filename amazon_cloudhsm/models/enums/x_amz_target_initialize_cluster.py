from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInitializeCluster(str, Enum):
    BALDR_API_SERVICE_INITIALIZE_CLUSTER = "BaldrApiService.InitializeCluster"

    __str__ = str.__str__


XAmzTargetInitializeClusterOrStr: TypeAlias = Annotated[
    XAmzTargetInitializeCluster | str, open_enum_validator(XAmzTargetInitializeCluster)
]
