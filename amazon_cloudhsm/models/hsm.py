from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class Hsm(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone that contains the HSM."""

    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The identifier (ID) of the cluster that contains the HSM."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The subnet that contains the HSM's elastic network interface (ENI)."""

    eni_id: Optional[str] = Field(default=UNSET, alias="EniId")
    """The identifier (ID) of the HSM's elastic network interface (ENI)."""

    eni_ip: Optional[str] = Field(default=UNSET, alias="EniIp")
    """The IP address of the HSM's elastic network interface (ENI)."""

    eni_ip_v6: Optional[str] = Field(default=UNSET, alias="EniIpV6")
    """The IPv6 address (if any) of the HSM's elastic network interface (ENI)."""

    hsm_id: str = Field(alias="HsmId")
    """The HSM's identifier (ID)."""

    hsm_type: Optional[str] = Field(default=UNSET, alias="HsmType")
    """The type of HSM."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The HSM's state."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A description of the HSM's state."""


class HsmDict(TypedDict):
    availability_zone: NotRequired[str]
    cluster_id: NotRequired[str]
    subnet_id: NotRequired[str]
    eni_id: NotRequired[str]
    eni_ip: NotRequired[str]
    eni_ip_v6: NotRequired[str]
    hsm_id: str
    hsm_type: NotRequired[str]
    state: NotRequired[StateOrStr]
    state_message: NotRequired[str]
