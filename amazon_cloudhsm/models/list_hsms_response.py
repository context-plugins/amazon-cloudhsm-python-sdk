from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListHsmsResponse(SdkBaseModel):
    hsm_list: Optional[list[str]] = Field(default=UNSET, alias="HsmList")
    """The list of ARNs that identify the HSMs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value to ListHsms to retrieve the next set of items."""


class ListHsmsResponseDict(TypedDict):
    hsm_list: NotRequired[list[str]]
    next_token: NotRequired[str]
