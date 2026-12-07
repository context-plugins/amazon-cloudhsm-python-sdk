from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyResponse(SdkBaseModel):
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy attached to a resource."""


class GetResourcePolicyResponseDict(TypedDict):
    policy: NotRequired[str]
