from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmTagApi(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_ADD_TAGS_TO_RESOURCE = "CloudHsmFrontendService.AddTagsToResource"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmTagApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmTagApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmTagApi)
]
