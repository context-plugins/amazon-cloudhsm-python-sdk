from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeBackups(str, Enum):
    BALDR_API_SERVICE_DESCRIBE_BACKUPS = "BaldrApiService.DescribeBackups"

    __str__ = str.__str__


XAmzTargetDescribeBackupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeBackups | str, open_enum_validator(XAmzTargetDescribeBackups)
]
