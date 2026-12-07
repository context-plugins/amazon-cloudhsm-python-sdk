from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeClusters(str, Enum):
    BALDR_API_SERVICE_DESCRIBE_CLUSTERS = "BaldrApiService.DescribeClusters"

    __str__ = str.__str__


XAmzTargetDescribeClustersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeClusters | str, open_enum_validator(XAmzTargetDescribeClusters)
]
