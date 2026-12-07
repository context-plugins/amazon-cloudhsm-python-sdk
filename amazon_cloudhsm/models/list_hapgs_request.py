from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListHapgsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value from a previous call to ListHapgs. Pass null if this is the first call."""


class ListHapgsRequestDict(TypedDict):
    next_token: NotRequired[str]
