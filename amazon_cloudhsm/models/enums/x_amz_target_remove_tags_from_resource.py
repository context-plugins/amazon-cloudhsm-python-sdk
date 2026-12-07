from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTagsFromResource(str, Enum):
    CLOUD_HSM_FRONTEND_SERVICE_REMOVE_TAGS_FROM_RESOURCE = "CloudHsmFrontendService.RemoveTagsFromResource"

    __str__ = str.__str__


XAmzTargetRemoveTagsFromResourceOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTagsFromResource | str, open_enum_validator(XAmzTargetRemoveTagsFromResource)
]
