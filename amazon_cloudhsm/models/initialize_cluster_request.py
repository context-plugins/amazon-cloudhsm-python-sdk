from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InitializeClusterRequest(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier (ID) of the cluster that you are claiming. To find the cluster ID, use DescribeClusters."""

    signed_cert: str = Field(alias="SignedCert")
    """The cluster certificate issued (signed) by your issuing certificate authority (CA). The certificate must be in
    PEM format and can contain a maximum of 5000 characters."""

    trust_anchor: str = Field(alias="TrustAnchor")
    """The issuing certificate of the issuing certificate authority (CA) that issued (signed) the cluster certificate.
    You must use a self-signed certificate. The certificate used to sign the HSM CSR must be directly available, and
    thus must be the root certificate. The certificate must be in PEM format and can contain a maximum of 5000
    characters."""


class InitializeClusterRequestDict(TypedDict):
    cluster_id: str
    signed_cert: str
    trust_anchor: str
