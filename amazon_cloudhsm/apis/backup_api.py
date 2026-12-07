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
from ..errors.delete_backup_error import DeleteBackupErrorBody, delete_backup_error_mapper
from ..errors.describe_backups_error import DescribeBackupsErrorBody, describe_backups_error_mapper
from ..errors.restore_backup_error import RestoreBackupErrorBody, restore_backup_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_backups import XAmzTargetDescribeBackupsOrStr
from ..models.enums.x_amz_target_restore_backup import XAmzTargetRestoreBackupOrStr
from ..server.server import Server


class BackupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BackupApiWithRawResponse(client, server, auth)

    def delete_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is
        made. For more information on restoring a backup, see RestoreBackup. Cross-account use: No. You cannot perform
        this operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_backup(x_amz_target, request_options=request_options))

    def describe_backups(
        self, x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared
        with you when the Shared parameter is true. This is a paginated operation, which means that each response might
        contain only a subset of all the backups. When the response contains only a subset of backups, it includes a
        NextToken value. Use this value in a subsequent DescribeBackups request to get more backups. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more backups to get.
        Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared
        with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException; CloudHsmTagException CloudHsmInternalFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_backups(x_amz_target, request_options=request_options))

    def restore_backup(
        self, x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Restores a specified CloudHSM backup that is in the PENDING_DELETION state. For more information on deleting
        a backup, see DeleteBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a
        different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_backup(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BackupApiWithRawResponse:
        return self._with_raw_response


class AsyncBackupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBackupApiWithRawResponse(client, server, auth)

    async def delete_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is
        made. For more information on restoring a backup, see RestoreBackup. Cross-account use: No. You cannot perform
        this operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_backup(x_amz_target, request_options=request_options))

    async def describe_backups(
        self, x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared
        with you when the Shared parameter is true. This is a paginated operation, which means that each response might
        contain only a subset of all the backups. When the response contains only a subset of backups, it includes a
        NextToken value. Use this value in a subsequent DescribeBackups request to get more backups. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more backups to get.
        Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared
        with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException; CloudHsmTagException CloudHsmInternalFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_backups(x_amz_target, request_options=request_options))

    async def restore_backup(
        self, x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Restores a specified CloudHSM backup that is in the PENDING_DELETION state. For more information on deleting
        a backup, see DeleteBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a
        different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.restore_backup(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBackupApiWithRawResponse:
        return self._with_raw_response


class BackupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBackupErrorBody]:
        """Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is
        made. For more information on restoring a backup, see RestoreBackup. Cross-account use: No. You cannot perform
        this operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBackup"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_backup_error_mapper,
            request_options=request_options,
        )

    def describe_backups(
        self, x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBackupsErrorBody]:
        """Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared
        with you when the Shared parameter is true. This is a paginated operation, which means that each response might
        contain only a subset of all the backups. When the response contains only a subset of backups, it includes a
        NextToken value. Use this value in a subsequent DescribeBackups request to get more backups. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more backups to get.
        Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared
        with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBackups"),
            headers=[
                param[XAmzTargetDescribeBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_backups_error_mapper,
            request_options=request_options,
        )

    def restore_backup(
        self, x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreBackupErrorBody]:
        """Restores a specified CloudHSM backup that is in the PENDING_DELETION state. For more information on deleting
        a backup, see DeleteBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a
        different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreBackup"),
            headers=[
                param[XAmzTargetRestoreBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_backup_error_mapper,
            request_options=request_options,
        )


class AsyncBackupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_backup(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBackupErrorBody]:
        """Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is
        made. For more information on restoring a backup, see RestoreBackup. Cross-account use: No. You cannot perform
        this operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBackup"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_backup_error_mapper,
            request_options=request_options,
        )

    async def describe_backups(
        self, x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBackupsErrorBody]:
        """Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared
        with you when the Shared parameter is true. This is a paginated operation, which means that each response might
        contain only a subset of all the backups. When the response contains only a subset of backups, it includes a
        NextToken value. Use this value in a subsequent DescribeBackups request to get more backups. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more backups to get.
        Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared
        with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeBackups"),
            headers=[
                param[XAmzTargetDescribeBackupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_backups_error_mapper,
            request_options=request_options,
        )

    async def restore_backup(
        self, x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreBackupErrorBody]:
        """Restores a specified CloudHSM backup that is in the PENDING_DELETION state. For more information on deleting
        a backup, see DeleteBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a
        different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreBackup"),
            headers=[
                param[XAmzTargetRestoreBackupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_backup_error_mapper,
            request_options=request_options,
        )
