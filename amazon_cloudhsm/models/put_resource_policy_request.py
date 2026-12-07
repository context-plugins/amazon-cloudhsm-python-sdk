from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyRequest(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource to which you want to attach a policy."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy you want to associate with a resource. For an example policy, see Working with shared backups in the
    CloudHSM User Guide"""


class PutResourcePolicyRequestDict(TypedDict):
    resource_arn: NotRequired[str]
    policy: NotRequired[str]
