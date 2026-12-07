from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup import Backup, BackupDict


class ModifyBackupAttributesResponse(SdkBaseModel):
    backup: Optional[Backup] = Field(default=UNSET, alias="Backup")


class ModifyBackupAttributesResponseDict(TypedDict):
    backup: NotRequired[BackupDict]
