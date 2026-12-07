from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateHapgErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateHapgError:
    def map(self, status_code: int, content: bytes) -> CreateHapgErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_hapg_error_mapper: Final[ErrorMapper[CreateHapgErrorBody]] = _CreateHapgError()
