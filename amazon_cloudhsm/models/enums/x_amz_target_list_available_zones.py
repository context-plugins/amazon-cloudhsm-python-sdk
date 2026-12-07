from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAvailableZones(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_LIST_AVAILABLE_ZONES = "CloudHsmFrontendService.ListAvailableZones"

    __str__ = str.__str__


XAmzTargetListAvailableZonesOrStr: TypeAlias = Annotated[
    XAmzTargetListAvailableZones | str, open_enum_validator(XAmzTargetListAvailableZones)
]
