from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListHapgsResponse(SdkBaseModel):
    hapg_list: list[str] = Field(alias="HapgList")
    """The list of high-availability partition groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value to ListHapgs to retrieve the next set of items."""


class ListHapgsResponseDict(TypedDict):
    hapg_list: list[str]
    next_token: NotRequired[str]
