from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteHsmResponse(SdkBaseModel):
    status: str = Field(alias="Status")
    """The status of the operation."""


class DeleteHsmResponseDict(TypedDict):
    status: str
