from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeHsmRequest(SdkBaseModel):
    hsm_arn: Optional[str] = Field(default=UNSET, alias="HsmArn")
    """The ARN of the HSM. Either the HsmArn or the SerialNumber parameter must be specified."""

    hsm_serial_number: Optional[str] = Field(default=UNSET, alias="HsmSerialNumber")
    """The serial number of the HSM. Either the HsmArn or the HsmSerialNumber parameter must be specified."""


class DescribeHsmRequestDict(TypedDict):
    hsm_arn: NotRequired[str]
    hsm_serial_number: NotRequired[str]
