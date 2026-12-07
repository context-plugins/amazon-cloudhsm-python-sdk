from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsFromResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the AWS CloudHSM resource."""

    tag_key_list: list[str] = Field(alias="TagKeyList")
    """The tag key or keys to remove. Specify only the tag key to remove (not the value). To overwrite the value for an
    existing tag, use AddTagsToResource."""


class RemoveTagsFromResourceRequestDict(TypedDict):
    resource_arn: str
    tag_key_list: list[str]
