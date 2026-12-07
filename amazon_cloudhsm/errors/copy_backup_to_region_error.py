from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CopyBackupToRegionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CopyBackupToRegionError:
    def map(self, status_code: int, content: bytes) -> CopyBackupToRegionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


copy_backup_to_region_error_mapper: Final[ErrorMapper[CopyBackupToRegionErrorBody]] = _CopyBackupToRegionError()
