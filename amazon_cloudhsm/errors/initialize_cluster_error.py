from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

InitializeClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _InitializeClusterError:
    def map(self, status_code: int, content: bytes) -> InitializeClusterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


initialize_cluster_error_mapper: Final[ErrorMapper[InitializeClusterErrorBody]] = _InitializeClusterError()
