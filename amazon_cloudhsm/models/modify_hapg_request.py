from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyHapgRequest(SdkBaseModel):
    hapg_arn: str = Field(alias="HapgArn")
    """The ARN of the high-availability partition group to modify."""

    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The new label for the high-availability partition group."""

    partition_serial_list: Optional[list[str]] = Field(default=UNSET, alias="PartitionSerialList")
    """The list of partition serial numbers to make members of the high-availability partition group."""


class ModifyHapgRequestDict(TypedDict):
    hapg_arn: str
    label: NotRequired[str]
    partition_serial_list: NotRequired[list[str]]
