from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteHsmErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteHsmError:
    def map(self, status_code: int, content: bytes) -> DeleteHsmErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_hsm_error_mapper: Final[ErrorMapper[DeleteHsmErrorBody]] = _DeleteHsmError()
