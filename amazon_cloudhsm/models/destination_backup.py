from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DestinationBackup(SdkBaseModel):
    create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTimestamp")
    """The date and time when both the source backup was created."""

    source_region: Optional[str] = Field(default=UNSET, alias="SourceRegion")
    """The AWS region that contains the source backup from which the new backup was copied."""

    source_backup: Optional[str] = Field(default=UNSET, alias="SourceBackup")
    """The identifier (ID) of the source backup from which the new backup was copied."""

    source_cluster: Optional[str] = Field(default=UNSET, alias="SourceCluster")
    """The identifier (ID) of the cluster containing the source backup from which the new backup was copied."""


class DestinationBackupDict(TypedDict):
    create_timestamp: NotRequired[RFC3339DateTime]
    source_region: NotRequired[str]
    source_backup: NotRequired[str]
    source_cluster: NotRequired[str]
