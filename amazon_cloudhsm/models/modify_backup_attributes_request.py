from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModifyBackupAttributesRequest(SdkBaseModel):
    backup_id: str = Field(alias="BackupId")
    """The identifier (ID) of the backup to modify. To find the ID of a backup, use the DescribeBackups operation."""

    never_expires: bool = Field(alias="NeverExpires")
    """Specifies whether the service should exempt a backup from the retention policy for the cluster. True exempts a
    backup from the retention policy. False means the service applies the backup retention policy defined at the
    cluster."""


class ModifyBackupAttributesRequestDict(TypedDict):
    backup_id: str
    never_expires: bool
