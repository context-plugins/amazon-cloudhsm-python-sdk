from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmResourcePolicyApi(str, Enum):
    BALDR_API_SERVICE_DELETE_RESOURCE_POLICY = "BaldrApiService.DeleteResourcePolicy"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmResourcePolicyApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmResourcePolicyApi)
]
