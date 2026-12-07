from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyHapg(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_MODIFY_HAPG = "CloudHsmFrontendService.ModifyHapg"

    __str__ = str.__str__


XAmzTargetModifyHapgOrStr: TypeAlias = Annotated[XAmzTargetModifyHapg | str, open_enum_validator(XAmzTargetModifyHapg)]
