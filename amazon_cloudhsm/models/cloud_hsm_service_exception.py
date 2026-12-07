from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudHsmServiceException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Additional information about the error."""

    retryable: Optional[bool] = UNSET
    """Indicates if the action can be retried."""


class CloudHsmServiceExceptionDict(TypedDict):
    message: NotRequired[str]
    retryable: NotRequired[bool]
