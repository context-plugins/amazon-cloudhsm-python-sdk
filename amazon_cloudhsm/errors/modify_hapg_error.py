from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyHapgErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyHapgError:
    def map(self, status_code: int, content: bytes) -> ModifyHapgErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_hapg_error_mapper: Final[ErrorMapper[ModifyHapgErrorBody]] = _ModifyHapgError()
