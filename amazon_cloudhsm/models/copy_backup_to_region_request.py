from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CopyBackupToRegionRequest(SdkBaseModel):
    destination_region: str = Field(alias="DestinationRegion")
    """The AWS region that will contain your copied CloudHSM cluster backup."""

    backup_id: str = Field(alias="BackupId")
    """The ID of the backup that will be copied to the destination region."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """Tags to apply to the destination backup during creation. If you specify tags, only these tags will be applied to
    the destination backup. If you do not specify tags, the service copies tags from the source backup to the
    destination backup."""


class CopyBackupToRegionRequestDict(TypedDict):
    destination_region: str
    backup_id: str
    tag_list: NotRequired[list[TagModelDict]]
