from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeHapgRequest(SdkBaseModel):
    hapg_arn: str = Field(alias="HapgArn")
    """The ARN of the high-availability partition group to describe."""


class DescribeHapgRequestDict(TypedDict):
    hapg_arn: str
