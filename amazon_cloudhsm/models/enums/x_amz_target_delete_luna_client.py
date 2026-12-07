from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLunaClient(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_DELETE_LUNA_CLIENT = "CloudHsmFrontendService.DeleteLunaClient"

    __str__ = str.__str__


XAmzTargetDeleteLunaClientOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLunaClient | str, open_enum_validator(XAmzTargetDeleteLunaClient)
]
