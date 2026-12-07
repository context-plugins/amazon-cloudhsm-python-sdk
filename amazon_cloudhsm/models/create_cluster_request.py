from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_retention_policy import BackupRetentionPolicy, BackupRetentionPolicyDict
from .enums.mode_create_cluster_request import ModeCreateClusterRequestOrStr
from .enums.network_type_create_cluster_request import NetworkTypeCreateClusterRequestOrStr
from .tag_model import TagModel, TagModelDict


class CreateClusterRequest(SdkBaseModel):
    backup_retention_policy: Optional[BackupRetentionPolicy] = Field(default=UNSET, alias="BackupRetentionPolicy")
    hsm_type: str = Field(alias="HsmType")
    """The type of HSM to use in the cluster. The allowed values are hsm1.medium and hsm2m.medium."""

    source_backup_id: Optional[str] = Field(default=UNSET, alias="SourceBackupId")
    """The identifier (ID) or the Amazon Resource Name (ARN) of the cluster backup to restore. Use this value to restore
    the cluster from a backup instead of creating a new cluster. To find the backup ID or ARN, use DescribeBackups. If
    using a backup in another account, the full ARN must be supplied."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The identifiers (IDs) of the subnets where you are creating the cluster. You must specify at least one subnet. If
    you specify multiple subnets, they must meet the following criteria: All subnets must be in the same virtual private
    cloud (VPC). You can specify only one subnet per Availability Zone."""

    network_type: Optional[NetworkTypeCreateClusterRequestOrStr] = Field(default=UNSET, alias="NetworkType")
    """The NetworkType to create a cluster with. The allowed values are IPV4 and DUALSTACK."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """Tags to apply to the CloudHSM cluster during creation."""

    mode: Optional[ModeCreateClusterRequestOrStr] = Field(default=UNSET, alias="Mode")
    """The mode to use in the cluster. The allowed values are FIPS and NON_FIPS."""


class CreateClusterRequestDict(TypedDict):
    backup_retention_policy: NotRequired[BackupRetentionPolicyDict]
    hsm_type: str
    source_backup_id: NotRequired[str]
    subnet_ids: list[str]
    network_type: NotRequired[NetworkTypeCreateClusterRequestOrStr]
    tag_list: NotRequired[list[TagModelDict]]
    mode: NotRequired[ModeCreateClusterRequestOrStr]
