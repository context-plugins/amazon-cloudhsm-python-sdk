from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBackupsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value that you received in the previous response. Use this value to get more backups."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of backups to return in the response. When there are more backups than the number you specify,
    the response contains a NextToken value."""

    filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the items returned in the response. Use the backupIds filter to return only the
    specified backups. Specify backups by their backup identifier (ID). Use the sourceBackupIds filter to return only
    the backups created from a source backup. The sourceBackupID of a source backup is returned by the
    CopyBackupToRegion operation. Use the clusterIds filter to return only the backups for the specified clusters.
    Specify clusters by their cluster identifier (ID). Use the states filter to return only backups that match the
    specified state. Use the neverExpires filter to return b"""

    shared: Optional[bool] = Field(default=UNSET, alias="Shared")
    """Describe backups that are shared with you. By default when using this option, the command returns backups that
    have been shared using a standard Resource Access Manager resource share. In order for a backup that was shared
    using the PutResourcePolicy command to be returned, the share must be promoted to a standard resource share using
    the RAM PromoteResourceShareCreatedFromPolicy API operation. For more information about sharing backups, see Working
    with shared backups in the CloudHSM User Guide."""

    sort_ascending: Optional[bool] = Field(default=UNSET, alias="SortAscending")
    """Designates whether or not to sort the return backups by ascending chronological order of generation."""


class DescribeBackupsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[dict[str, Any]]
    shared: NotRequired[bool]
    sort_ascending: NotRequired[bool]
