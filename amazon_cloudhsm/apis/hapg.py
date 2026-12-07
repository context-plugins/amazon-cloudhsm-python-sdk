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
from ..errors.create_hapg_error import CreateHapgErrorBody, create_hapg_error_mapper
from ..errors.delete_hapg_error import DeleteHapgErrorBody, delete_hapg_error_mapper
from ..errors.describe_hapg_error import DescribeHapgErrorBody, describe_hapg_error_mapper
from ..errors.list_hapgs_error import ListHapgsErrorBody, list_hapgs_error_mapper
from ..errors.modify_hapg_error import ModifyHapgErrorBody, modify_hapg_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_hapg_api import XAmzTargetAmazonCloudHsmHapgApiOrStr
from ..models.enums.x_amz_target_delete_hapg import XAmzTargetDeleteHapgOrStr
from ..models.enums.x_amz_target_describe_hapg import XAmzTargetDescribeHapgOrStr
from ..models.enums.x_amz_target_list_hapgs import XAmzTargetListHapgsOrStr
from ..models.enums.x_amz_target_modify_hapg import XAmzTargetModifyHapgOrStr
from ..server.server import Server


class Hapg:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HapgWithRawResponse(client, server, auth)

    def create_hapg(
        self, x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates a high-availability partition group. A high-availability partition group is a group of partitions that
        spans multiple physical HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_hapg(x_amz_target, request_options=request_options))

    def delete_hapg(
        self, x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_hapg(x_amz_target, request_options=request_options))

    def describe_hapg(
        self, x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_hapg(x_amz_target, request_options=request_options))

    def list_hapgs(
        self, x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the high-availability partition groups for the account. This operation supports pagination with the use of
        the NextToken member. If more results are available, the NextToken member of the response contains a token that
        you pass in the next call to ListHapgs to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_hapgs(x_amz_target, request_options=request_options))

    def modify_hapg(
        self, x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an existing high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.modify_hapg(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> HapgWithRawResponse:
        return self._with_raw_response


class AsyncHapg:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHapgWithRawResponse(client, server, auth)

    async def create_hapg(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates a high-availability partition group. A high-availability partition group is a group of partitions that
        spans multiple physical HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_hapg(x_amz_target, request_options=request_options))

    async def delete_hapg(
        self, x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_hapg(x_amz_target, request_options=request_options))

    async def describe_hapg(
        self, x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_hapg(x_amz_target, request_options=request_options))

    async def list_hapgs(
        self, x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the high-availability partition groups for the account. This operation supports pagination with the use of
        the NextToken member. If more results are available, the NextToken member of the response contains a token that
        you pass in the next call to ListHapgs to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_hapgs(x_amz_target, request_options=request_options))

    async def modify_hapg(
        self, x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an existing high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.modify_hapg(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHapgWithRawResponse:
        return self._with_raw_response


class HapgWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_hapg(
        self, x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates a high-availability partition group. A high-availability partition group is a group of partitions that
        spans multiple physical HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateHapg"),
            headers=[
                param[XAmzTargetAmazonCloudHsmHapgApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_hapg_error_mapper,
            request_options=request_options,
        )

    def delete_hapg(
        self, x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteHapg"),
            headers=[
                param[XAmzTargetDeleteHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_hapg_error_mapper,
            request_options=request_options,
        )

    def describe_hapg(
        self, x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeHapg"),
            headers=[
                param[XAmzTargetDescribeHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_hapg_error_mapper,
            request_options=request_options,
        )

    def list_hapgs(
        self, x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListHapgsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the high-availability partition groups for the account. This operation supports pagination with the use of
        the NextToken member. If more results are available, the NextToken member of the response contains a token that
        you pass in the next call to ListHapgs to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListHapgs"),
            headers=[
                param[XAmzTargetListHapgsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_hapgs_error_mapper,
            request_options=request_options,
        )

    def modify_hapg(
        self, x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an existing high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyHapg"),
            headers=[
                param[XAmzTargetModifyHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_hapg_error_mapper,
            request_options=request_options,
        )


class AsyncHapgWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_hapg(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates a high-availability partition group. A high-availability partition group is a group of partitions that
        spans multiple physical HSMs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateHapg"),
            headers=[
                param[XAmzTargetAmazonCloudHsmHapgApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_hapg_error_mapper,
            request_options=request_options,
        )

    async def delete_hapg(
        self, x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteHapg"),
            headers=[
                param[XAmzTargetDeleteHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_hapg_error_mapper,
            request_options=request_options,
        )

    async def describe_hapg(
        self, x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about a high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeHapg"),
            headers=[
                param[XAmzTargetDescribeHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_hapg_error_mapper,
            request_options=request_options,
        )

    async def list_hapgs(
        self, x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListHapgsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the high-availability partition groups for the account. This operation supports pagination with the use of
        the NextToken member. If more results are available, the NextToken member of the response contains a token that
        you pass in the next call to ListHapgs to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListHapgs"),
            headers=[
                param[XAmzTargetListHapgsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_hapgs_error_mapper,
            request_options=request_options,
        )

    async def modify_hapg(
        self, x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyHapgErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an existing high-availability partition group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyHapg"),
            headers=[
                param[XAmzTargetModifyHapgOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_hapg_error_mapper,
            request_options=request_options,
        )
