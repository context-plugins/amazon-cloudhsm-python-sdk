from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The cluster identifier (ID) for the cluster whose tags you are getting. To find the cluster ID, use
    DescribeClusters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value that you received in the previous response. Use this value to get more tags."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of tags to return in the response. When there are more tags than the number you specify, the
    response contains a NextToken value."""


class ListTagsRequestDict(TypedDict):
    resource_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
