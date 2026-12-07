from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetConfigResponse(SdkBaseModel):
    config_type: Optional[str] = Field(default=UNSET, alias="ConfigType")
    """The type of credentials."""

    config_file: Optional[str] = Field(default=UNSET, alias="ConfigFile")
    """The chrystoki.conf configuration file."""

    config_cred: Optional[str] = Field(default=UNSET, alias="ConfigCred")
    """The certificate file containing the server.pem files of the HSMs."""


class GetConfigResponseDict(TypedDict):
    config_type: NotRequired[str]
    config_file: NotRequired[str]
    config_cred: NotRequired[str]
