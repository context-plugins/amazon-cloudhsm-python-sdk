from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateHapgRequest(SdkBaseModel):
    label: str = Field(alias="Label")
    """The label of the new high-availability partition group."""


class CreateHapgRequestDict(TypedDict):
    label: str
