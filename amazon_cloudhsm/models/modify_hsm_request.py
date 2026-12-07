from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyHsmRequest(SdkBaseModel):
    hsm_arn: str = Field(alias="HsmArn")
    """The ARN of the HSM to modify."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The new identifier of the subnet that the HSM is in. The new subnet must be in the same Availability Zone as the
    current subnet."""

    eni_ip: Optional[str] = Field(default=UNSET, alias="EniIp")
    """The new IP address for the elastic network interface (ENI) attached to the HSM. If the HSM is moved to a
    different subnet, and an IP address is not specified, an IP address will be randomly chosen from the CIDR range of
    the new subnet."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="IamRoleArn")
    """The new IAM role ARN."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """The new external ID."""

    syslog_ip: Optional[str] = Field(default=UNSET, alias="SyslogIp")
    """The new IP address for the syslog monitoring server. The AWS CloudHSM service only supports one syslog monitoring
    server."""


class ModifyHsmRequestDict(TypedDict):
    hsm_arn: str
    subnet_id: NotRequired[str]
    eni_ip: NotRequired[str]
    iam_role_arn: NotRequired[str]
    external_id: NotRequired[str]
    syslog_ip: NotRequired[str]
