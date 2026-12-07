from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteHapg(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DELETE_HAPG = "CloudHsmFrontendService.DeleteHapg"

    __str__ = str.__str__


XAmzTargetDeleteHapgOrStr: TypeAlias = Annotated[XAmzTargetDeleteHapg | str, open_enum_validator(XAmzTargetDeleteHapg)]
