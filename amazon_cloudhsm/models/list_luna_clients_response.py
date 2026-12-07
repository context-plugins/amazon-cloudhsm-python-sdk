from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLunaClientsResponse(SdkBaseModel):
    client_list: list[str] = Field(alias="ClientList")
    """The list of clients."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this to ListLunaClients to retrieve the next set of items."""


class ListLunaClientsResponseDict(TypedDict):
    client_list: list[str]
    next_token: NotRequired[str]
