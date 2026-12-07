from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.client_version import ClientVersionOrStr


class GetConfigRequest(SdkBaseModel):
    client_arn: str = Field(alias="ClientArn")
    """The ARN of the client."""

    client_version: ClientVersionOrStr = Field(alias="ClientVersion")
    """The client version."""

    hapg_list: list[str] = Field(alias="HapgList")
    """A list of ARNs that identify the high-availability partition groups that are associated with the client."""


class GetConfigRequestDict(TypedDict):
    client_arn: str
    client_version: ClientVersionOrStr
    hapg_list: list[str]
