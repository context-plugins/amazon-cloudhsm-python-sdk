from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.subscription_type import SubscriptionTypeOrStr


class DescribeHsmResponse(SdkBaseModel):
    hsm_arn: Optional[str] = Field(default=UNSET, alias="HsmArn")
    """The ARN of the HSM."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The status of the HSM."""

    status_details: Optional[str] = Field(default=UNSET, alias="StatusDetails")
    """Contains additional information about the status of the HSM."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone that the HSM is in."""

    eni_id: Optional[str] = Field(default=UNSET, alias="EniId")
    """The identifier of the elastic network interface (ENI) attached to the HSM."""

    eni_ip: Optional[str] = Field(default=UNSET, alias="EniIp")
    """The IP address assigned to the HSM's ENI."""

    subscription_type: Optional[SubscriptionTypeOrStr] = Field(default=UNSET, alias="SubscriptionType")
    subscription_start_date: Optional[str] = Field(default=UNSET, alias="SubscriptionStartDate")
    """The subscription start date."""

    subscription_end_date: Optional[str] = Field(default=UNSET, alias="SubscriptionEndDate")
    """The subscription end date."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the VPC that the HSM is in."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The identifier of the subnet that the HSM is in."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="IamRoleArn")
    """The ARN of the IAM role assigned to the HSM."""

    serial_number: Optional[str] = Field(default=UNSET, alias="SerialNumber")
    """The serial number of the HSM."""

    vendor_name: Optional[str] = Field(default=UNSET, alias="VendorName")
    """The name of the HSM vendor."""

    hsm_type: Optional[str] = Field(default=UNSET, alias="HsmType")
    """The HSM model type."""

    software_version: Optional[str] = Field(default=UNSET, alias="SoftwareVersion")
    """The HSM software version."""

    ssh_public_key: Optional[str] = Field(default=UNSET, alias="SshPublicKey")
    """The public SSH key."""

    ssh_key_last_updated: Optional[str] = Field(default=UNSET, alias="SshKeyLastUpdated")
    """The date and time that the SSH key was last updated."""

    server_cert_uri: Optional[str] = Field(default=UNSET, alias="ServerCertUri")
    """The URI of the certificate server."""

    server_cert_last_updated: Optional[str] = Field(default=UNSET, alias="ServerCertLastUpdated")
    """The date and time that the server certificate was last updated."""

    partitions: Optional[list[str]] = Field(default=UNSET, alias="Partitions")
    """The list of partitions on the HSM."""


class DescribeHsmResponseDict(TypedDict):
    hsm_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    status_details: NotRequired[str]
    availability_zone: NotRequired[str]
    eni_id: NotRequired[str]
    eni_ip: NotRequired[str]
    subscription_type: NotRequired[SubscriptionTypeOrStr]
    subscription_start_date: NotRequired[str]
    subscription_end_date: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    iam_role_arn: NotRequired[str]
    serial_number: NotRequired[str]
    vendor_name: NotRequired[str]
    hsm_type: NotRequired[str]
    software_version: NotRequired[str]
    ssh_public_key: NotRequired[str]
    ssh_key_last_updated: NotRequired[str]
    server_cert_uri: NotRequired[str]
    server_cert_last_updated: NotRequired[str]
    partitions: NotRequired[list[str]]
