from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeHsmErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeHsmError:
    def map(self, status_code: int, content: bytes) -> DescribeHsmErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_hsm_error_mapper: Final[ErrorMapper[DescribeHsmErrorBody]] = _DescribeHsmError()
