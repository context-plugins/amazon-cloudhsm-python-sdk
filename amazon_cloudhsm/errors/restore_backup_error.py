from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreBackupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreBackupError:
    def map(self, status_code: int, content: bytes) -> RestoreBackupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_backup_error_mapper: Final[ErrorMapper[RestoreBackupErrorBody]] = _RestoreBackupError()
