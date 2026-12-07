from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The cluster identifier (ID) for the cluster that you are tagging. To find the cluster ID, use
    DescribeClusters."""

    tag_list: list[TagModel] = Field(alias="TagList")
    """A list of one or more tags."""


class TagResourceRequestDict(TypedDict):
    resource_id: str
    tag_list: list[TagModelDict]
