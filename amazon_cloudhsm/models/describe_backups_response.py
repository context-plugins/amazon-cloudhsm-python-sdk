from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup import Backup, BackupDict


class DescribeBackupsResponse(SdkBaseModel):
    backups: Optional[list[Backup]] = Field(default=UNSET, alias="Backups")
    """A list of backups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates that the response contains only a subset of backups. Use this value in a
    subsequent DescribeBackups request to get more backups."""


class DescribeBackupsResponseDict(TypedDict):
    backups: NotRequired[list[BackupDict]]
    next_token: NotRequired[str]
