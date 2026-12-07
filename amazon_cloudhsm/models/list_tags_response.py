from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsResponse(SdkBaseModel):
    tag_list: list[TagModel] = Field(alias="TagList")
    """A list of tags."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates that the response contains only a subset of tags. Use this value in a subsequent
    ListTags request to get more tags."""


class ListTagsResponseDict(TypedDict):
    tag_list: list[TagModelDict]
    next_token: NotRequired[str]
