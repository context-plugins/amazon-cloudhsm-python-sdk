from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyBackupAttributes(str, Enum):
    BALDR_API_SERVICE_MODIFY_BACKUP_ATTRIBUTES = "BaldrApiService.ModifyBackupAttributes"

    __str__ = str.__str__


XAmzTargetModifyBackupAttributesOrStr: TypeAlias = Annotated[
    XAmzTargetModifyBackupAttributes | str, open_enum_validator(XAmzTargetModifyBackupAttributes)
]
