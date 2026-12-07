from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTags(str, Enum):
    BALDR_API_SERVICE_LIST_TAGS = "BaldrApiService.ListTags"

    __str__ = str.__str__


XAmzTargetListTagsOrStr: TypeAlias = Annotated[XAmzTargetListTags | str, open_enum_validator(XAmzTargetListTags)]
