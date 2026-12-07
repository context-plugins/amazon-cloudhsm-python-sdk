from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLunaClientsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLunaClientsError:
    def map(self, status_code: int, content: bytes) -> ListLunaClientsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_luna_clients_error_mapper: Final[ErrorMapper[ListLunaClientsErrorBody]] = _ListLunaClientsError()
