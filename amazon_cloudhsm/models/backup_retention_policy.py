from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class BackupRetentionPolicy(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of backup retention policy. For the DAYS type, the value is the number of days to retain backups."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Use a value between 7 - 379."""


class BackupRetentionPolicyDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    value: NotRequired[str]
