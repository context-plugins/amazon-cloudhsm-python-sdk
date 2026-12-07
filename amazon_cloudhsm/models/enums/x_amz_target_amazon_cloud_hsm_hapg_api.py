from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmHapgApi(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_CREATE_HAPG = "CloudHsmFrontendService.CreateHapg"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmHapgApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmHapgApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmHapgApi)
]
