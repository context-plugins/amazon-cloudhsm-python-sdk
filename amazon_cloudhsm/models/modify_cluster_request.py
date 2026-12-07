from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_retention_policy import BackupRetentionPolicy, BackupRetentionPolicyDict


class ModifyClusterRequest(SdkBaseModel):
    hsm_type: Optional[str] = Field(default=UNSET, alias="HsmType")
    """The desired HSM type of the cluster."""

    backup_retention_policy: Optional[BackupRetentionPolicy] = Field(default=UNSET, alias="BackupRetentionPolicy")
    cluster_id: str = Field(alias="ClusterId")
    """The identifier (ID) of the cluster that you want to modify. To find the cluster ID, use DescribeClusters."""


class ModifyClusterRequestDict(TypedDict):
    hsm_type: NotRequired[str]
    backup_retention_policy: NotRequired[BackupRetentionPolicyDict]
    cluster_id: str
