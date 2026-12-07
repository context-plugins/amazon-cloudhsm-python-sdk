from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcePolicyResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource from which the policy was deleted."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy previously attached to the resource."""


class DeleteResourcePolicyResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    policy: NotRequired[str]
