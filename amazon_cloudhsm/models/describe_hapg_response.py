from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_cloud_hsm_hapg_api import StateAmazonCloudHsmHapgApiOrStr


class DescribeHapgResponse(SdkBaseModel):
    hapg_arn: Optional[str] = Field(default=UNSET, alias="HapgArn")
    """The ARN of the high-availability partition group."""

    hapg_serial: Optional[str] = Field(default=UNSET, alias="HapgSerial")
    """The serial number of the high-availability partition group."""

    hsms_last_action_failed: Optional[list[str]] = Field(default=UNSET, alias="HsmsLastActionFailed")
    hsms_pending_deletion: Optional[list[str]] = Field(default=UNSET, alias="HsmsPendingDeletion")
    hsms_pending_registration: Optional[list[str]] = Field(default=UNSET, alias="HsmsPendingRegistration")
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The label for the high-availability partition group."""

    last_modified_timestamp: Optional[str] = Field(default=UNSET, alias="LastModifiedTimestamp")
    """The date and time the high-availability partition group was last modified."""

    partition_serial_list: Optional[list[str]] = Field(default=UNSET, alias="PartitionSerialList")
    """The list of partition serial numbers that belong to the high-availability partition group."""

    state: Optional[StateAmazonCloudHsmHapgApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the high-availability partition group."""


class DescribeHapgResponseDict(TypedDict):
    hapg_arn: NotRequired[str]
    hapg_serial: NotRequired[str]
    hsms_last_action_failed: NotRequired[list[str]]
    hsms_pending_deletion: NotRequired[list[str]]
    hsms_pending_registration: NotRequired[list[str]]
    label: NotRequired[str]
    last_modified_timestamp: NotRequired[str]
    partition_serial_list: NotRequired[list[str]]
    state: NotRequired[StateAmazonCloudHsmHapgApiOrStr]
