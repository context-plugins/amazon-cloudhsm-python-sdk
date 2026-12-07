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
from ..errors.create_luna_client_error import CreateLunaClientErrorBody, create_luna_client_error_mapper
from ..errors.delete_luna_client_error import DeleteLunaClientErrorBody, delete_luna_client_error_mapper
from ..errors.describe_luna_client_error import DescribeLunaClientErrorBody, describe_luna_client_error_mapper
from ..errors.list_luna_clients_error import ListLunaClientsErrorBody, list_luna_clients_error_mapper
from ..errors.modify_luna_client_error import ModifyLunaClientErrorBody, modify_luna_client_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_luna_client_api import XAmzTargetAmazonCloudHsmLunaClientApiOrStr
from ..models.enums.x_amz_target_delete_luna_client import XAmzTargetDeleteLunaClientOrStr
from ..models.enums.x_amz_target_describe_luna_client import XAmzTargetDescribeLunaClientOrStr
from ..models.enums.x_amz_target_list_luna_clients import XAmzTargetListLunaClientsOrStr
from ..models.enums.x_amz_target_modify_luna_client import XAmzTargetModifyLunaClientOrStr
from ..server.server import Server


class LunaClient:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LunaClientWithRawResponse(client, server, auth)

    def create_luna_client(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_luna_client(x_amz_target, request_options=request_options))

    def delete_luna_client(
        self, x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_luna_client(x_amz_target, request_options=request_options))

    def describe_luna_client(
        self, x_amz_target: XAmzTargetDescribeLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_luna_client(x_amz_target, request_options=request_options))

    def list_luna_clients(
        self, x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists all of the clients. This operation supports pagination with the use of the NextToken member. If more
        results are available, the NextToken member of the response contains a token that you pass in the next call to
        ListLunaClients to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_luna_clients(x_amz_target, request_options=request_options))

    def modify_luna_client(
        self, x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies the certificate used by the client. This action can potentially start a workflow to install the new
        certificate on the client's HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_luna_client(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LunaClientWithRawResponse:
        return self._with_raw_response


class AsyncLunaClient:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLunaClientWithRawResponse(client, server, auth)

    async def create_luna_client(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_luna_client(x_amz_target, request_options=request_options))

    async def delete_luna_client(
        self, x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_luna_client(x_amz_target, request_options=request_options))

    async def describe_luna_client(
        self,
        x_amz_target: XAmzTargetDescribeLunaClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_luna_client(x_amz_target, request_options=request_options))

    async def list_luna_clients(
        self, x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists all of the clients. This operation supports pagination with the use of the NextToken member. If more
        results are available, the NextToken member of the response contains a token that you pass in the next call to
        ListLunaClients to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_luna_clients(x_amz_target, request_options=request_options))

    async def modify_luna_client(
        self, x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies the certificate used by the client. This action can potentially start a workflow to install the new
        certificate on the client's HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_luna_client(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLunaClientWithRawResponse:
        return self._with_raw_response


class LunaClientWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_luna_client(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateLunaClient"),
            headers=[
                param[XAmzTargetAmazonCloudHsmLunaClientApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_luna_client_error_mapper,
            request_options=request_options,
        )

    def delete_luna_client(
        self, x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteLunaClient"),
            headers=[
                param[XAmzTargetDeleteLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_luna_client_error_mapper,
            request_options=request_options,
        )

    def describe_luna_client(
        self, x_amz_target: XAmzTargetDescribeLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeLunaClient"),
            headers=[
                param[XAmzTargetDescribeLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_luna_client_error_mapper,
            request_options=request_options,
        )

    def list_luna_clients(
        self, x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLunaClientsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists all of the clients. This operation supports pagination with the use of the NextToken member. If more
        results are available, the NextToken member of the response contains a token that you pass in the next call to
        ListLunaClients to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListLunaClients"),
            headers=[
                param[XAmzTargetListLunaClientsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_luna_clients_error_mapper,
            request_options=request_options,
        )

    def modify_luna_client(
        self, x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies the certificate used by the client. This action can potentially start a workflow to install the new
        certificate on the client's HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyLunaClient"),
            headers=[
                param[XAmzTargetModifyLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_luna_client_error_mapper,
            request_options=request_options,
        )


class AsyncLunaClientWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_luna_client(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateLunaClient"),
            headers=[
                param[XAmzTargetAmazonCloudHsmLunaClientApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_luna_client_error_mapper,
            request_options=request_options,
        )

    async def delete_luna_client(
        self, x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteLunaClient"),
            headers=[
                param[XAmzTargetDeleteLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_luna_client_error_mapper,
            request_options=request_options,
        )

    async def describe_luna_client(
        self,
        x_amz_target: XAmzTargetDescribeLunaClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeLunaClient"),
            headers=[
                param[XAmzTargetDescribeLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_luna_client_error_mapper,
            request_options=request_options,
        )

    async def list_luna_clients(
        self, x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListLunaClientsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists all of the clients. This operation supports pagination with the use of the NextToken member. If more
        results are available, the NextToken member of the response contains a token that you pass in the next call to
        ListLunaClients to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListLunaClients"),
            headers=[
                param[XAmzTargetListLunaClientsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_luna_clients_error_mapper,
            request_options=request_options,
        )

    async def modify_luna_client(
        self, x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyLunaClientErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies the certificate used by the client. This action can potentially start a workflow to install the new
        certificate on the client's HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyLunaClient"),
            headers=[
                param[XAmzTargetModifyLunaClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_luna_client_error_mapper,
            request_options=request_options,
        )
