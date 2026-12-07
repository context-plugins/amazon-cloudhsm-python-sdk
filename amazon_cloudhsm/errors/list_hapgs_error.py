from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListHapgsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListHapgsError:
    def map(self, status_code: int, content: bytes) -> ListHapgsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_hapgs_error_mapper: Final[ErrorMapper[ListHapgsErrorBody]] = _ListHapgsError()
