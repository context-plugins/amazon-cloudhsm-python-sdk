from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteHsm(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DELETE_HSM = "CloudHsmFrontendService.DeleteHsm"

    __str__ = str.__str__


XAmzTargetDeleteHsmOrStr: TypeAlias = Annotated[XAmzTargetDeleteHsm | str, open_enum_validator(XAmzTargetDeleteHsm)]
