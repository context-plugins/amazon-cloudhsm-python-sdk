from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBackupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBackupsError:
    def map(self, status_code: int, content: bytes) -> DescribeBackupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_backups_error_mapper: Final[ErrorMapper[DescribeBackupsErrorBody]] = _DescribeBackupsError()
