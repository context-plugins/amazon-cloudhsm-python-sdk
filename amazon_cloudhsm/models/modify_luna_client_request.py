from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModifyLunaClientRequest(SdkBaseModel):
    client_arn: str = Field(alias="ClientArn")
    """The ARN of the client."""

    certificate: str = Field(alias="Certificate")
    """The new certificate for the client."""


class ModifyLunaClientRequestDict(TypedDict):
    client_arn: str
    certificate: str
