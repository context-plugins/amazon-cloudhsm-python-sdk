from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeHapg(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HAPG = "CloudHsmFrontendService.DescribeHapg"

    __str__ = str.__str__


XAmzTargetDescribeHapgOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeHapg | str, open_enum_validator(XAmzTargetDescribeHapg)
]
