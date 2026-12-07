from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListHapgs(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_LIST_HAPGS = "CloudHsmFrontendService.ListHapgs"

    __str__ = str.__str__


XAmzTargetListHapgsOrStr: TypeAlias = Annotated[XAmzTargetListHapgs | str, open_enum_validator(XAmzTargetListHapgs)]
