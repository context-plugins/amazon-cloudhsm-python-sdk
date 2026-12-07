from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .backup_retention_policy import BackupRetentionPolicy, BackupRetentionPolicyDict
from .certificates import Certificates, CertificatesDict
from .enums.backup_policy import BackupPolicyOrStr
from .enums.mode_amazon_cloud_hsm_cluster_api import ModeAmazonCloudHsmClusterApiOrStr
from .enums.network_type import NetworkTypeOrStr
from .enums.state_cluster import StateClusterOrStr
from .hsm import Hsm, HsmDict
from .tag_model import TagModel, TagModelDict


class Cluster(SdkBaseModel):
    backup_policy: Optional[BackupPolicyOrStr] = Field(default=UNSET, alias="BackupPolicy")
    """The cluster's backup policy."""

    backup_retention_policy: Optional[BackupRetentionPolicy] = Field(default=UNSET, alias="BackupRetentionPolicy")
    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The cluster's identifier (ID)."""

    create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTimestamp")
    """The date and time when the cluster was created."""

    hsms: Optional[list[Hsm]] = Field(default=UNSET, alias="Hsms")
    """Contains information about the HSMs in the cluster."""

    hsm_type: Optional[str] = Field(default=UNSET, alias="HsmType")
    """The type of HSM that the cluster contains."""

    hsm_type_rollback_expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="HsmTypeRollbackExpiration")
    """The timestamp until when the cluster can be rolled back to its original HSM type."""

    pre_co_password: Optional[str] = Field(default=UNSET, alias="PreCoPassword")
    """The default password for the cluster's Pre-Crypto Officer (PRECO) user."""

    security_group: Optional[str] = Field(default=UNSET, alias="SecurityGroup")
    """The identifier (ID) of the cluster's security group."""

    source_backup_id: Optional[str] = Field(default=UNSET, alias="SourceBackupId")
    """The identifier (ID) of the backup used to create the cluster. This value exists only when the cluster was created
    from a backup."""

    state: Optional[StateClusterOrStr] = Field(default=UNSET, alias="State")
    """The cluster's state."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A description of the cluster's state."""

    subnet_mapping: Optional[dict[str, str]] = Field(default=UNSET, alias="SubnetMapping")
    """A map from availability zone to the cluster’s subnet in that availability zone."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier (ID) of the virtual private cloud (VPC) that contains the cluster."""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="NetworkType")
    """The cluster's NetworkType can be IPv4 (the default) or DUALSTACK. The IPv4 NetworkType restricts communication
    between your application and the hardware security modules (HSMs) to the IPv4 protocol only. The DUALSTACK
    NetworkType enables communication over both IPv4 and IPv6 protocols. To use DUALSTACK, configure your virtual
    private cloud (VPC) and subnets to support both IPv4 and IPv6. This configuration involves adding IPv6 Classless
    Inter-Domain Routing (CIDR) blocks to the existing IPv4 CIDR blocks in your subnets. The NetworkType you choose
    affects the network addressing options for your"""

    certificates: Optional[Certificates] = Field(default=UNSET, alias="Certificates")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """The list of tags for the cluster."""

    mode: Optional[ModeAmazonCloudHsmClusterApiOrStr] = Field(default=UNSET, alias="Mode")
    """The mode of the cluster."""


class ClusterDict(TypedDict):
    backup_policy: NotRequired[BackupPolicyOrStr]
    backup_retention_policy: NotRequired[BackupRetentionPolicyDict]
    cluster_id: NotRequired[str]
    create_timestamp: NotRequired[RFC3339DateTime]
    hsms: NotRequired[list[HsmDict]]
    hsm_type: NotRequired[str]
    hsm_type_rollback_expiration: NotRequired[RFC3339DateTime]
    pre_co_password: NotRequired[str]
    security_group: NotRequired[str]
    source_backup_id: NotRequired[str]
    state: NotRequired[StateClusterOrStr]
    state_message: NotRequired[str]
    subnet_mapping: NotRequired[dict[str, str]]
    vpc_id: NotRequired[str]
    network_type: NotRequired[NetworkTypeOrStr]
    certificates: NotRequired[CertificatesDict]
    tag_list: NotRequired[list[TagModelDict]]
    mode: NotRequired[ModeAmazonCloudHsmClusterApiOrStr]
