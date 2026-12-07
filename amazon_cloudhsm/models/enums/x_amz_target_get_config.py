from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetConfig(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_GET_CONFIG = "CloudHsmFrontendService.GetConfig"

    __str__ = str.__str__


XAmzTargetGetConfigOrStr: TypeAlias = Annotated[XAmzTargetGetConfig | str, open_enum_validator(XAmzTargetGetConfig)]
