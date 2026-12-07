from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyHsmResponse(SdkBaseModel):
    hsm_arn: Optional[str] = Field(default=UNSET, alias="HsmArn")
    """The ARN of the HSM."""


class ModifyHsmResponseDict(TypedDict):
    hsm_arn: NotRequired[str]
