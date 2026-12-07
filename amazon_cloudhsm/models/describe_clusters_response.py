from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class DescribeClustersResponse(SdkBaseModel):
    clusters: Optional[list[Cluster]] = Field(default=UNSET, alias="Clusters")
    """A list of clusters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An opaque string that indicates that the response contains only a subset of clusters. Use this value in a
    subsequent DescribeClusters request to get more clusters."""


class DescribeClustersResponseDict(TypedDict):
    clusters: NotRequired[list[ClusterDict]]
    next_token: NotRequired[str]
