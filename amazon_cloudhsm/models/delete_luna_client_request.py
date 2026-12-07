from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLunaClientRequest(SdkBaseModel):
    client_arn: str = Field(alias="ClientArn")
    """The ARN of the client to delete."""


class DeleteLunaClientRequestDict(TypedDict):
    client_arn: str
