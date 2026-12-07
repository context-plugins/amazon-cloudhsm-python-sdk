from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteHapgRequest(SdkBaseModel):
    hapg_arn: str = Field(alias="HapgArn")
    """The ARN of the high-availability partition group to delete."""


class DeleteHapgRequestDict(TypedDict):
    hapg_arn: str
