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
from ..errors.create_hsm_error import CreateHsmErrorBody, create_hsm_error_mapper
from ..errors.delete_hsm_error import DeleteHsmErrorBody, delete_hsm_error_mapper
from ..errors.describe_hsm_error import DescribeHsmErrorBody, describe_hsm_error_mapper
from ..errors.list_hsms_error import ListHsmsErrorBody, list_hsms_error_mapper
from ..errors.modify_hsm_error import ModifyHsmErrorBody, modify_hsm_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_hsm_api import XAmzTargetAmazonCloudHsmHsmApiOrStr
from ..models.enums.x_amz_target_delete_hsm import XAmzTargetDeleteHsmOrStr
from ..models.enums.x_amz_target_describe_hsm import XAmzTargetDescribeHsmOrStr
from ..models.enums.x_amz_target_list_hsms import XAmzTargetListHsmsOrStr
from ..models.enums.x_amz_target_modify_hsm import XAmzTargetModifyHsmOrStr
from ..server.server import Server


class HsmApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HsmApiWithRawResponse(client, server, auth)

    def create_hsm(
        self, x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an uninitialized HSM instance. There is an upfront fee charged for each HSM instance that you create
        with the CreateHsm operation. If you accidentally provision an HSM and want to request a refund, delete the
        instance using the DeleteHsm operation, go to the AWS Support Center, create a new case, and select Account and
        Billing Support. It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the
        HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_hsm(x_amz_target, request_options=request_options))

    def delete_hsm(
        self, x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_hsm(x_amz_target, request_options=request_options))

    def describe_hsm(
        self, x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_hsm(x_amz_target, request_options=request_options))

    def list_hsms(
        self, x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves the identifiers of all of the HSMs provisioned for the current customer. This operation supports
        pagination with the use of the NextToken member. If more results are available, the NextToken member of the
        response contains a token that you pass in the next call to ListHsms to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_hsms(x_amz_target, request_options=request_options))

    def modify_hsm(
        self, x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an HSM. This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM
        service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service
        is configured for high availability, and consider executing this operation during a maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.modify_hsm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> HsmApiWithRawResponse:
        return self._with_raw_response


class AsyncHsmApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHsmApiWithRawResponse(client, server, auth)

    async def create_hsm(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an uninitialized HSM instance. There is an upfront fee charged for each HSM instance that you create
        with the CreateHsm operation. If you accidentally provision an HSM and want to request a refund, delete the
        instance using the DeleteHsm operation, go to the AWS Support Center, create a new case, and select Account and
        Billing Support. It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the
        HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_hsm(x_amz_target, request_options=request_options))

    async def delete_hsm(
        self, x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_hsm(x_amz_target, request_options=request_options))

    async def describe_hsm(
        self, x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_hsm(x_amz_target, request_options=request_options))

    async def list_hsms(
        self, x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves the identifiers of all of the HSMs provisioned for the current customer. This operation supports
        pagination with the use of the NextToken member. If more results are available, the NextToken member of the
        response contains a token that you pass in the next call to ListHsms to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_hsms(x_amz_target, request_options=request_options))

    async def modify_hsm(
        self, x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an HSM. This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM
        service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service
        is configured for high availability, and consider executing this operation during a maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.modify_hsm(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHsmApiWithRawResponse:
        return self._with_raw_response


class HsmApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_hsm(
        self, x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an uninitialized HSM instance. There is an upfront fee charged for each HSM instance that you create
        with the CreateHsm operation. If you accidentally provision an HSM and want to request a refund, delete the
        instance using the DeleteHsm operation, go to the AWS Support Center, create a new case, and select Account and
        Billing Support. It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the
        HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateHsm"),
            headers=[
                param[XAmzTargetAmazonCloudHsmHsmApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_hsm_error_mapper,
            request_options=request_options,
        )

    def delete_hsm(
        self, x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteHsm"),
            headers=[
                param[XAmzTargetDeleteHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_hsm_error_mapper,
            request_options=request_options,
        )

    def describe_hsm(
        self, x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeHsm"),
            headers=[
                param[XAmzTargetDescribeHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_hsm_error_mapper,
            request_options=request_options,
        )

    def list_hsms(
        self, x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListHsmsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves the identifiers of all of the HSMs provisioned for the current customer. This operation supports
        pagination with the use of the NextToken member. If more results are available, the NextToken member of the
        response contains a token that you pass in the next call to ListHsms to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListHsms"),
            headers=[
                param[XAmzTargetListHsmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_hsms_error_mapper,
            request_options=request_options,
        )

    def modify_hsm(
        self, x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an HSM. This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM
        service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service
        is configured for high availability, and consider executing this operation during a maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyHsm"),
            headers=[
                param[XAmzTargetModifyHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_hsm_error_mapper,
            request_options=request_options,
        )


class AsyncHsmApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_hsm(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Creates an uninitialized HSM instance. There is an upfront fee charged for each HSM instance that you create
        with the CreateHsm operation. If you accidentally provision an HSM and want to request a refund, delete the
        instance using the DeleteHsm operation, go to the AWS Support Center, create a new case, and select Account and
        Billing Support. It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the
        HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#CreateHsm"),
            headers=[
                param[XAmzTargetAmazonCloudHsmHsmApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_hsm_error_mapper,
            request_options=request_options,
        )

    async def delete_hsm(
        self, x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DeleteHsm"),
            headers=[
                param[XAmzTargetDeleteHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_hsm_error_mapper,
            request_options=request_options,
        )

    async def describe_hsm(
        self, x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#DescribeHsm"),
            headers=[
                param[XAmzTargetDescribeHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_hsm_error_mapper,
            request_options=request_options,
        )

    async def list_hsms(
        self, x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListHsmsErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Retrieves the identifiers of all of the HSMs provisioned for the current customer. This operation supports
        pagination with the use of the NextToken member. If more results are available, the NextToken member of the
        response contains a token that you pass in the next call to ListHsms to retrieve the next set of items.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListHsms"),
            headers=[
                param[XAmzTargetListHsmsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_hsms_error_mapper,
            request_options=request_options,
        )

    async def modify_hsm(
        self, x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyHsmErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Modifies an HSM. This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM
        service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service
        is configured for high availability, and consider executing this operation during a maintenance window.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ModifyHsm"),
            headers=[
                param[XAmzTargetModifyHsmOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_hsm_error_mapper,
            request_options=request_options,
        )
