from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_backup import DestinationBackup, DestinationBackupDict


class CopyBackupToRegionResponse(SdkBaseModel):
    destination_backup: Optional[DestinationBackup] = Field(default=UNSET, alias="DestinationBackup")


class CopyBackupToRegionResponseDict(TypedDict):
    destination_backup: NotRequired[DestinationBackupDict]
