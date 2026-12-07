from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLunaClientRequest(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label for the client."""

    certificate: str = Field(alias="Certificate")
    """The contents of a Base64-Encoded X.509 v3 certificate to be installed on the HSMs used by this client."""


class CreateLunaClientRequestDict(TypedDict):
    label: NotRequired[str]
    certificate: str
