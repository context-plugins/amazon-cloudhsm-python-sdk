from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_resource_policy_error import DeleteResourcePolicyErrorBody, delete_resource_policy_error_mapper
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_resource_policy_api import (
    XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_resource_policy import XAmzTargetGetResourcePolicyOrStr
from ..models.enums.x_amz_target_put_resource_policy import XAmzTargetPutResourcePolicyOrStr
from ..server.server import Server


class ResourcePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcePolicyWithRawResponse(client, server, auth)

    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared
        and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any
        clusters created from that backup. Cross-account use: No. You cannot perform this operation on an CloudHSM
        resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options))

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the resource policy document attached to a given resource. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for
        example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources
        support CloudHSM resource policies: Backup - The resource policy allows you to describe the backup and restore a
        cluster from the backup in another Amazon Web Services account. In order to share a backup, it must be in a
        'READY' state and you must own it. While you can share a backup using the CloudHSM PutResourcePolicy operation,
        we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the
        policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared
        resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with
        them, you must promote the backup to a standard RAM Resource Share using the RAM
        PromoteResourceShareCreatedFromPolicy API operation. For more information, see Working with shared backups in
        the CloudHSM User Guide Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a
        different Amazon Web

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcePolicyWithRawResponse:
        return self._with_raw_response


class AsyncResourcePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcePolicyWithRawResponse(client, server, auth)

    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared
        and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any
        clusters created from that backup. Cross-account use: No. You cannot perform this operation on an CloudHSM
        resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_policy(x_amz_target, request_options=request_options)
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the resource policy document attached to a given resource. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for
        example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources
        support CloudHSM resource policies: Backup - The resource policy allows you to describe the backup and restore a
        cluster from the backup in another Amazon Web Services account. In order to share a backup, it must be in a
        'READY' state and you must own it. While you can share a backup using the CloudHSM PutResourcePolicy operation,
        we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the
        policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared
        resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with
        them, you must promote the backup to a standard RAM Resource Share using the RAM
        PromoteResourceShareCreatedFromPolicy API operation. For more information, see Working with shared backups in
        the CloudHSM User Guide Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a
        different Amazon Web

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcePolicyWithRawResponse:
        return self._with_raw_response


class ResourcePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared
        and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any
        clusters created from that backup. Cross-account use: No. You cannot perform this operation on an CloudHSM
        resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the resource policy document attached to a given resource. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def put_resource_policy(
        self, x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for
        example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources
        support CloudHSM resource policies: Backup - The resource policy allows you to describe the backup and restore a
        cluster from the backup in another Amazon Web Services account. In order to share a backup, it must be in a
        'READY' state and you must own it. While you can share a backup using the CloudHSM PutResourcePolicy operation,
        we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the
        policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared
        resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with
        them, you must promote the backup to a standard RAM Resource Share using the RAM
        PromoteResourceShareCreatedFromPolicy API operation. For more information, see Working with shared backups in
        the CloudHSM User Guide Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a
        different Amazon Web

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncResourcePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_resource_policy(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourcePolicyErrorBody]:
        """Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared
        and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any
        clusters created from that backup. Cross-account use: No. You cannot perform this operation on an CloudHSM
        resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcePolicy"),
            headers=[
                param[XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the resource policy document attached to a given resource. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def put_resource_policy(
        self,
        x_amz_target: XAmzTargetPutResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourcePolicyErrorBody]:
        """Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for
        example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources
        support CloudHSM resource policies: Backup - The resource policy allows you to describe the backup and restore a
        cluster from the backup in another Amazon Web Services account. In order to share a backup, it must be in a
        'READY' state and you must own it. While you can share a backup using the CloudHSM PutResourcePolicy operation,
        we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the
        policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared
        resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with
        them, you must promote the backup to a standard RAM Resource Share using the RAM
        PromoteResourceShareCreatedFromPolicy API operation. For more information, see Working with shared backups in
        the CloudHSM User Guide Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a
        different Amazon Web

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourcePolicy"),
            headers=[
                param[XAmzTargetPutResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )
