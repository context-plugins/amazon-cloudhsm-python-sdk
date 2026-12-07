from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLunaClientErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLunaClientError:
    def map(self, status_code: int, content: bytes) -> CreateLunaClientErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_luna_client_error_mapper: Final[ErrorMapper[CreateLunaClientErrorBody]] = _CreateLunaClientError()
