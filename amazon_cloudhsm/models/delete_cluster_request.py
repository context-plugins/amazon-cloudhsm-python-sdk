from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteClusterRequest(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier (ID) of the cluster that you are deleting. To find the cluster ID, use DescribeClusters."""


class DeleteClusterRequestDict(TypedDict):
    cluster_id: str
