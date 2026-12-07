from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup import Backup, BackupDict


class RestoreBackupResponse(SdkBaseModel):
    backup: Optional[Backup] = Field(default=UNSET, alias="Backup")


class RestoreBackupResponseDict(TypedDict):
    backup: NotRequired[BackupDict]
