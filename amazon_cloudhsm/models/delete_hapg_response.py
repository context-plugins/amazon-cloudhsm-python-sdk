from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteHapgResponse(SdkBaseModel):
    status: str = Field(alias="Status")
    """The status of the action."""


class DeleteHapgResponseDict(TypedDict):
    status: str
