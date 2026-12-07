from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RestoreBackupRequest(SdkBaseModel):
    backup_id: str = Field(alias="BackupId")
    """The ID of the backup to be restored. To find the ID of a backup, use the DescribeBackups operation."""


class RestoreBackupRequestDict(TypedDict):
    backup_id: str
