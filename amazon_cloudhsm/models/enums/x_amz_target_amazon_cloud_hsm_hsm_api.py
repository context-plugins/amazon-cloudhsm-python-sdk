from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmHsmApi(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_CREATE_HSM = "CloudHsmFrontendService.CreateHsm"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmHsmApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmHsmApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmHsmApi)
]
