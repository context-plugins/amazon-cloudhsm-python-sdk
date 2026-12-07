from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetConfigError:
    def map(self, status_code: int, content: bytes) -> GetConfigErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_config_error_mapper: Final[ErrorMapper[GetConfigErrorBody]] = _GetConfigError()
