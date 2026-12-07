from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLunaClientsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value from a previous call to ListLunaClients. Pass null if this is the first call."""


class ListLunaClientsRequestDict(TypedDict):
    next_token: NotRequired[str]
