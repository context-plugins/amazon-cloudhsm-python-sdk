from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tag_list: list[TagModel] = Field(alias="TagList")
    """One or more tags."""


class ListTagsForResourceResponseDict(TypedDict):
    tag_list: list[TagModelDict]
