from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmLunaClientApi(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_CREATE_LUNA_CLIENT = "CloudHsmFrontendService.CreateLunaClient"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmLunaClientApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmLunaClientApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmLunaClientApi)
]
