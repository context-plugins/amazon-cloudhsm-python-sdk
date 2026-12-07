from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource to which a policy is attached."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy attached to a resource."""


class PutResourcePolicyResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    policy: NotRequired[str]
