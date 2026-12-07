from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCluster(str, Enum):
    BALDR_API_SERVICE_DELETE_CLUSTER = "BaldrApiService.DeleteCluster"

    __str__ = str.__str__


XAmzTargetDeleteClusterOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCluster | str, open_enum_validator(XAmzTargetDeleteCluster)
]
