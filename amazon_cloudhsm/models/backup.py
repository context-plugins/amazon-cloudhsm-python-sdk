from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.backup_state import BackupStateOrStr
from .enums.mode import ModeOrStr
from .tag_model import TagModel, TagModelDict


class Backup(SdkBaseModel):
    backup_id: str = Field(alias="BackupId")
    """The identifier (ID) of the backup."""

    backup_arn: Optional[str] = Field(default=UNSET, alias="BackupArn")
    """The Amazon Resource Name (ARN) of the backup."""

    backup_state: Optional[BackupStateOrStr] = Field(default=UNSET, alias="BackupState")
    """The state of the backup."""

    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The identifier (ID) of the cluster that was backed up."""

    create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTimestamp")
    """The date and time when the backup was created."""

    copy_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CopyTimestamp")
    """The date and time when the backup was copied from a source backup."""

    never_expires: Optional[bool] = Field(default=UNSET, alias="NeverExpires")
    """Specifies whether the service should exempt a backup from the retention policy for the cluster. True exempts a
    backup from the retention policy. False means the service applies the backup retention policy defined at the
    cluster."""

    source_region: Optional[str] = Field(default=UNSET, alias="SourceRegion")
    """The AWS Region that contains the source backup from which the new backup was copied."""

    source_backup: Optional[str] = Field(default=UNSET, alias="SourceBackup")
    """The identifier (ID) of the source backup from which the new backup was copied."""

    source_cluster: Optional[str] = Field(default=UNSET, alias="SourceCluster")
    """The identifier (ID) of the cluster containing the source backup from which the new backup was copied."""

    delete_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTimestamp")
    """The date and time when the backup will be permanently deleted."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The list of tags for the backup."""

    hsm_type: Optional[str] = Field(default=UNSET, alias="HsmType")
    """The HSM type used to create the backup."""

    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """The mode of the cluster that was backed up."""


class BackupDict(TypedDict):
    backup_id: str
    backup_arn: NotRequired[str]
    backup_state: NotRequired[BackupStateOrStr]
    cluster_id: NotRequired[str]
    create_timestamp: NotRequired[RFC3339DateTime]
    copy_timestamp: NotRequired[RFC3339DateTime]
    never_expires: NotRequired[bool]
    source_region: NotRequired[str]
    source_backup: NotRequired[str]
    source_cluster: NotRequired[str]
    delete_timestamp: NotRequired[RFC3339DateTime]
    tag_list: NotRequired[list[TagModelDict]]
    hsm_type: NotRequired[str]
    mode: NotRequired[ModeOrStr]
