from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListHsms(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_LIST_HSMS = "CloudHsmFrontendService.ListHsms"

    __str__ = str.__str__


XAmzTargetListHsmsOrStr: TypeAlias = Annotated[XAmzTargetListHsms | str, open_enum_validator(XAmzTargetListHsms)]
