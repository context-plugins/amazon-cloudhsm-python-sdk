from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeLunaClientResponse(SdkBaseModel):
    client_arn: Optional[str] = Field(default=UNSET, alias="ClientArn")
    """The ARN of the client."""

    certificate: Optional[str] = Field(default=UNSET, alias="Certificate")
    """The certificate installed on the HSMs used by this client."""

    certificate_fingerprint: Optional[str] = Field(default=UNSET, alias="CertificateFingerprint")
    """The certificate fingerprint."""

    last_modified_timestamp: Optional[str] = Field(default=UNSET, alias="LastModifiedTimestamp")
    """The date and time the client was last modified."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label of the client."""


class DescribeLunaClientResponseDict(TypedDict):
    client_arn: NotRequired[str]
    certificate: NotRequired[str]
    certificate_fingerprint: NotRequired[str]
    last_modified_timestamp: NotRequired[str]
    label: NotRequired[str]
