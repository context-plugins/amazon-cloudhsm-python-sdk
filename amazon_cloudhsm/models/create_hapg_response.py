from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateHapgResponse(SdkBaseModel):
    hapg_arn: Optional[str] = Field(default=UNSET, alias="HapgArn")
    """The ARN of the high-availability partition group."""


class CreateHapgResponseDict(TypedDict):
    hapg_arn: NotRequired[str]
