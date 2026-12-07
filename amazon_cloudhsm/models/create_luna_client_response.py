from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLunaClientResponse(SdkBaseModel):
    client_arn: Optional[str] = Field(default=UNSET, alias="ClientArn")
    """The ARN of the client."""


class CreateLunaClientResponseDict(TypedDict):
    client_arn: NotRequired[str]
