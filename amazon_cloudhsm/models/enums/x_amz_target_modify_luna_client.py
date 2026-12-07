from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyLunaClient(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_MODIFY_LUNA_CLIENT = "CloudHsmFrontendService.ModifyLunaClient"

    __str__ = str.__str__


XAmzTargetModifyLunaClientOrStr: TypeAlias = Annotated[
    XAmzTargetModifyLunaClient | str, open_enum_validator(XAmzTargetModifyLunaClient)
]
