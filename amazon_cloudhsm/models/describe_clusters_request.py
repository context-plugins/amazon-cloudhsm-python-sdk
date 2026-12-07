from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeClustersRequest(SdkBaseModel):
    filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the items returned in the response. Use the clusterIds filter to return only the
    specified clusters. Specify clusters by their cluster identifier (ID). Use the vpcIds filter to return only the
    clusters in the specified virtual private clouds (VPCs). Specify VPCs by their VPC identifier (ID). Use the states
    filter to return only clusters that match the specified state."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value that you received in the previous response. Use this value to get more clusters."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of clusters to return in the response. When there are more clusters than the number you
    specify, the response contains a NextToken value."""


class DescribeClustersRequestDict(TypedDict):
    filters: NotRequired[dict[str, Any]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
