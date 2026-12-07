from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackupState(str, Enum):
    """The state of the backup."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    READY = "READY"
    DELETED = "DELETED"
    PENDING_DELETION = "PENDING_DELETION"

    __str__ = str.__str__


BackupStateOrStr: TypeAlias = Annotated[BackupState | str, open_enum_validator(BackupState)]
