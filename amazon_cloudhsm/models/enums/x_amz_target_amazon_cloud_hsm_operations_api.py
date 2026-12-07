from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudHsmOperationsApi(str, Enum):
    BALDR_API_SERVICE_COPY_BACKUP_TO_REGION = "BaldrApiService.CopyBackupToRegion"

    __str__ = str.__str__


XAmzTargetAmazonCloudHsmOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudHsmOperationsApi | str, open_enum_validator(XAmzTargetAmazonCloudHsmOperationsApi)
]
