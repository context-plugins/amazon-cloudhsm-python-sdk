from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteHsmRequest(SdkBaseModel):
    hsm_arn: str = Field(alias="HsmArn")
    """The ARN of the HSM to delete."""


class DeleteHsmRequestDict(TypedDict):
    hsm_arn: str
