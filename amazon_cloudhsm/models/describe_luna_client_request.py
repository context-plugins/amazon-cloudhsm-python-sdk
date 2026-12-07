from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLunaClientRequest(SdkBaseModel):
    client_arn: Optional[str] = Field(default=UNSET, alias="ClientArn")
    """The ARN of the client."""

    certificate_fingerprint: Optional[str] = Field(default=UNSET, alias="CertificateFingerprint")
    """The certificate fingerprint."""


class DescribeLunaClientRequestDict(TypedDict):
    client_arn: NotRequired[str]
    certificate_fingerprint: NotRequired[str]
