from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreBackup(str, Enum):
    BALDR_API_SERVICE_RESTORE_BACKUP = "BaldrApiService.RestoreBackup"

    __str__ = str.__str__


XAmzTargetRestoreBackupOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreBackup | str, open_enum_validator(XAmzTargetRestoreBackup)
]
