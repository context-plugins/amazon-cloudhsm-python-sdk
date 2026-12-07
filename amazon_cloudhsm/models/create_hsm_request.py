from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateHsmRequest(SdkBaseModel):
    subnet_id: str = Field(alias="SubnetId")
    """The identifier of the subnet in your VPC in which to place the HSM."""

    ssh_key: str = Field(alias="SshKey")
    """The SSH public key to install on the HSM."""

    eni_ip: Optional[str] = Field(default=UNSET, alias="EniIp")
    """The IP address to assign to the HSM's ENI. If an IP address is not specified, an IP address will be randomly
    chosen from the CIDR range of the subnet."""

    iam_role_arn: str = Field(alias="IamRoleArn")
    """The ARN of an IAM role to enable the AWS CloudHSM service to allocate an ENI on your behalf."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """The external ID from IamRoleArn, if present."""

    subscription_type: Literal["PRODUCTION"] = Field(default="PRODUCTION", alias="SubscriptionType")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A user-defined token to ensure idempotence. Subsequent calls to this operation with the same token will be
    ignored."""

    syslog_ip: Optional[str] = Field(default=UNSET, alias="SyslogIp")
    """The IP address for the syslog monitoring server. The AWS CloudHSM service only supports one syslog monitoring
    server."""


class CreateHsmRequestDict(TypedDict):
    subnet_id: str
    ssh_key: str
    eni_ip: NotRequired[str]
    iam_role_arn: str
    external_id: NotRequired[str]
    subscription_type: Literal["PRODUCTION"]
    client_token: NotRequired[str]
    syslog_ip: NotRequired[str]
