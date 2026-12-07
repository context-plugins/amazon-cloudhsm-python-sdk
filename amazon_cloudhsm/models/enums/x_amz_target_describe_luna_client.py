from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLunaClient(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_LUNA_CLIENT = "CloudHsmFrontendService.DescribeLunaClient"

    __str__ = str.__str__


XAmzTargetDescribeLunaClientOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLunaClient | str, open_enum_validator(XAmzTargetDescribeLunaClient)
]
