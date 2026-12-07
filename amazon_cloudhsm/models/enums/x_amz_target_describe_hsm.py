from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeHsm(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HSM = "CloudHsmFrontendService.DescribeHsm"

    __str__ = str.__str__


XAmzTargetDescribeHsmOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeHsm | str, open_enum_validator(XAmzTargetDescribeHsm)
]
