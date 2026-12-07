from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLunaClients(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_LIST_LUNA_CLIENTS = "CloudHsmFrontendService.ListLunaClients"

    __str__ = str.__str__


XAmzTargetListLunaClientsOrStr: TypeAlias = Annotated[
    XAmzTargetListLunaClients | str, open_enum_validator(XAmzTargetListLunaClients)
]
