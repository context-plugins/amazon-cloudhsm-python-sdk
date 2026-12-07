from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_cluster import StateClusterOrStr


class InitializeClusterResponse(SdkBaseModel):
    state: Optional[StateClusterOrStr] = Field(default=UNSET, alias="State")
    """The cluster's state."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A description of the cluster's state."""


class InitializeClusterResponseDict(TypedDict):
    state: NotRequired[StateClusterOrStr]
    state_message: NotRequired[str]
