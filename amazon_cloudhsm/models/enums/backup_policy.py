from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackupPolicy(str, Enum):
    """The cluster's backup policy."""

    DEFAULT = "DEFAULT"

    __str__ = str.__str__


BackupPolicyOrStr: TypeAlias = Annotated[BackupPolicy | str, open_enum_validator(BackupPolicy)]
