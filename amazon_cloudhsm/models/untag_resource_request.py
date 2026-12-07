from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The cluster identifier (ID) for the cluster whose tags you are removing. To find the cluster ID, use
    DescribeClusters."""

    tag_key_list: list[str] = Field(alias="TagKeyList")
    """A list of one or more tag keys for the tags that you are removing. Specify only the tag keys, not the tag
    values."""


class UntagResourceRequestDict(TypedDict):
    resource_id: str
    tag_key_list: list[str]
