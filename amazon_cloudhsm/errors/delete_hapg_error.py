from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteHapgErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteHapgError:
    def map(self, status_code: int, content: bytes) -> DeleteHapgErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_hapg_error_mapper: Final[ErrorMapper[DeleteHapgErrorBody]] = _DeleteHapgError()
