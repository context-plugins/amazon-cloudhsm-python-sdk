from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeAmazonCloudHsmClusterApi(str, Enum):
    """The mode of the cluster."""

    FIPS = "FIPS"
    NON_FIPS = "NON_FIPS"

    __str__ = str.__str__


ModeAmazonCloudHsmClusterApiOrStr: TypeAlias = Annotated[
    ModeAmazonCloudHsmClusterApi | str, open_enum_validator(ModeAmazonCloudHsmClusterApi)
]
