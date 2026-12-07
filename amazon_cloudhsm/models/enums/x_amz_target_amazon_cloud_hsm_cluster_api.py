from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmClusterApi(str, Enum):
    BALDR_API_SERVICE_CREATE_CLUSTER = "BaldrApiService.CreateCluster"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmClusterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmClusterApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmClusterApi)
]
