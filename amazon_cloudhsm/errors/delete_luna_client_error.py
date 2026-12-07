from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLunaClientErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLunaClientError:
    def map(self, status_code: int, content: bytes) -> DeleteLunaClientErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_luna_client_error_mapper: Final[ErrorMapper[DeleteLunaClientErrorBody]] = _DeleteLunaClientError()
