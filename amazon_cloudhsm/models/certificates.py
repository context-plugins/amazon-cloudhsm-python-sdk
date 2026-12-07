from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Certificates(SdkBaseModel):
    cluster_csr: Optional[str] = Field(default=UNSET, alias="ClusterCsr")
    """The cluster's certificate signing request (CSR). The CSR exists only when the cluster's state is
    UNINITIALIZED."""

    hsm_certificate: Optional[str] = Field(default=UNSET, alias="HsmCertificate")
    """The HSM certificate issued (signed) by the HSM hardware."""

    aws_hardware_certificate: Optional[str] = Field(default=UNSET, alias="AwsHardwareCertificate")
    """The HSM hardware certificate issued (signed) by CloudHSM."""

    manufacturer_hardware_certificate: Optional[str] = Field(default=UNSET, alias="ManufacturerHardwareCertificate")
    """The HSM hardware certificate issued (signed) by the hardware manufacturer."""

    cluster_certificate: Optional[str] = Field(default=UNSET, alias="ClusterCertificate")
    """The cluster certificate issued (signed) by the issuing certificate authority (CA) of the cluster's owner."""


class CertificatesDict(TypedDict):
    cluster_csr: NotRequired[str]
    hsm_certificate: NotRequired[str]
    aws_hardware_certificate: NotRequired[str]
    manufacturer_hardware_certificate: NotRequired[str]
    cluster_certificate: NotRequired[str]
