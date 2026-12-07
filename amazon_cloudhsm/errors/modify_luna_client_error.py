from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyLunaClientErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyLunaClientError:
    def map(self, status_code: int, content: bytes) -> ModifyLunaClientErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_luna_client_error_mapper: Final[ErrorMapper[ModifyLunaClientErrorBody]] = _ModifyLunaClientError()
