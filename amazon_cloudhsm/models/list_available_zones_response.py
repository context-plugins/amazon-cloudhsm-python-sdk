from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAvailableZonesResponse(SdkBaseModel):
    az_list: Optional[list[str]] = Field(default=UNSET, alias="AZList")
    """The list of Availability Zones that have available AWS CloudHSM capacity."""


class ListAvailableZonesResponseDict(TypedDict):
    az_list: NotRequired[list[str]]
