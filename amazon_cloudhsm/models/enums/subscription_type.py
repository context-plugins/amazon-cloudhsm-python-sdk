from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionType(str, Enum):
    PRODUCTION = "PRODUCTION"

    __str__ = str.__str__


SubscriptionTypeOrStr: TypeAlias = Annotated[SubscriptionType | str, open_enum_validator(SubscriptionType)]
