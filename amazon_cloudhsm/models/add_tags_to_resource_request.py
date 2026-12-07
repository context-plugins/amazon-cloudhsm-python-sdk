from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the AWS CloudHSM resource to tag."""

    tag_list: list[TagModel] = Field(alias="TagList")
    """One or more tags."""


class AddTagsToResourceRequestDict(TypedDict):
    resource_arn: str
    tag_list: list[TagModelDict]
