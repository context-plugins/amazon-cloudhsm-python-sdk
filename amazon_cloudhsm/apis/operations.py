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
from ..errors.copy_backup_to_region_error import CopyBackupToRegionErrorBody, copy_backup_to_region_error_mapper
from ..errors.get_config_error import GetConfigErrorBody, get_config_error_mapper
from ..errors.initialize_cluster_error import InitializeClusterErrorBody, initialize_cluster_error_mapper
from ..errors.list_available_zones_error import ListAvailableZonesErrorBody, list_available_zones_error_mapper
from ..errors.modify_backup_attributes_error import (
    ModifyBackupAttributesErrorBody,
    modify_backup_attributes_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_operations_api import XAmzTargetAmazonCloudHsmOperationsApiOrStr
from ..models.enums.x_amz_target_get_config import XAmzTargetGetConfigOrStr
from ..models.enums.x_amz_target_initialize_cluster import XAmzTargetInitializeClusterOrStr
from ..models.enums.x_amz_target_list_available_zones import XAmzTargetListAvailableZonesOrStr
from ..models.enums.x_amz_target_modify_backup_attributes import XAmzTargetModifyBackupAttributesOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def copy_backup_to_region(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copy an CloudHSM cluster backup to a different region. Cross-account use: No. You cannot perform this
        operation on an CloudHSM backup in a different Amazon Web Services account.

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
        return unwrap(self._with_raw_response.copy_backup_to_region(x_amz_target, request_options=request_options))

    def get_config(
        self, x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Gets
        the configuration files necessary to connect to all high availability partition groups the client is associated
        with.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_config(x_amz_target, request_options=request_options))

    def initialize_cluster(
        self, x_amz_target: XAmzTargetInitializeClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority
        (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate
        signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters. Cross-account use:
        No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.initialize_cluster(x_amz_target, request_options=request_options))

    def list_available_zones(
        self, x_amz_target: XAmzTargetListAvailableZonesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the Availability Zones that have available AWS CloudHSM capacity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_available_zones(x_amz_target, request_options=request_options))

    def modify_backup_attributes(
        self,
        x_amz_target: XAmzTargetModifyBackupAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies attributes for CloudHSM backup. Cross-account use: No. You cannot perform this operation on an
        CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_backup_attributes(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or overwrites one or more tags for the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException;
                CloudHsmResourceLimitExceededException; CloudHsmResourceNotFoundException; CloudHsmServiceException;
                CloudHsmTagException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tag or tags from the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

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
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def copy_backup_to_region(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copy an CloudHSM cluster backup to a different region. Cross-account use: No. You cannot perform this
        operation on an CloudHSM backup in a different Amazon Web Services account.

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
        return unwrap(
            await self._with_raw_response.copy_backup_to_region(x_amz_target, request_options=request_options)
        )

    async def get_config(
        self, x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Gets
        the configuration files necessary to connect to all high availability partition groups the client is associated
        with.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_config(x_amz_target, request_options=request_options))

    async def initialize_cluster(
        self,
        x_amz_target: XAmzTargetInitializeClusterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority
        (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate
        signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters. Cross-account use:
        No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.initialize_cluster(x_amz_target, request_options=request_options))

    async def list_available_zones(
        self,
        x_amz_target: XAmzTargetListAvailableZonesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the Availability Zones that have available AWS CloudHSM capacity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_available_zones(x_amz_target, request_options=request_options))

    async def modify_backup_attributes(
        self,
        x_amz_target: XAmzTargetModifyBackupAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies attributes for CloudHSM backup. Cross-account use: No. You cannot perform this operation on an
        CloudHSM backup in a different Amazon Web Services account.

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
            await self._with_raw_response.modify_backup_attributes(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or overwrites one or more tags for the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException;
                CloudHsmResourceLimitExceededException; CloudHsmResourceNotFoundException; CloudHsmServiceException;
                CloudHsmTagException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the specified tag or tags from the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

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
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def copy_backup_to_region(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyBackupToRegionErrorBody]:
        """Copy an CloudHSM cluster backup to a different region. Cross-account use: No. You cannot perform this
        operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CopyBackupToRegion"),
            headers=[
                param[XAmzTargetAmazonCloudHsmOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_backup_to_region_error_mapper,
            request_options=request_options,
        )

    def get_config(
        self, x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetConfigErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Gets
        the configuration files necessary to connect to all high availability partition groups the client is associated
        with.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#GetConfig"),
            headers=[
                param[XAmzTargetGetConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_config_error_mapper,
            request_options=request_options,
        )

    def initialize_cluster(
        self, x_amz_target: XAmzTargetInitializeClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitializeClusterErrorBody]:
        """Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority
        (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate
        signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters. Cross-account use:
        No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#InitializeCluster"),
            headers=[
                param[XAmzTargetInitializeClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=initialize_cluster_error_mapper,
            request_options=request_options,
        )

    def list_available_zones(
        self, x_amz_target: XAmzTargetListAvailableZonesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAvailableZonesErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the Availability Zones that have available AWS CloudHSM capacity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListAvailableZones"),
            headers=[
                param[XAmzTargetListAvailableZonesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_available_zones_error_mapper,
            request_options=request_options,
        )

    def modify_backup_attributes(
        self,
        x_amz_target: XAmzTargetModifyBackupAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyBackupAttributesErrorBody]:
        """Modifies attributes for CloudHSM backup. Cross-account use: No. You cannot perform this operation on an
        CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyBackupAttributes"),
            headers=[
                param[XAmzTargetModifyBackupAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_backup_attributes_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or overwrites one or more tags for the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the specified tag or tags from the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def copy_backup_to_region(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyBackupToRegionErrorBody]:
        """Copy an CloudHSM cluster backup to a different region. Cross-account use: No. You cannot perform this
        operation on an CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CopyBackupToRegion"),
            headers=[
                param[XAmzTargetAmazonCloudHsmOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_backup_to_region_error_mapper,
            request_options=request_options,
        )

    async def get_config(
        self, x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetConfigErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Gets
        the configuration files necessary to connect to all high availability partition groups the client is associated
        with.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#GetConfig"),
            headers=[
                param[XAmzTargetGetConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_config_error_mapper,
            request_options=request_options,
        )

    async def initialize_cluster(
        self,
        x_amz_target: XAmzTargetInitializeClusterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, InitializeClusterErrorBody]:
        """Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority
        (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate
        signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters. Cross-account use:
        No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#InitializeCluster"),
            headers=[
                param[XAmzTargetInitializeClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=initialize_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_available_zones(
        self,
        x_amz_target: XAmzTargetListAvailableZonesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAvailableZonesErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Lists the Availability Zones that have available AWS CloudHSM capacity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListAvailableZones"),
            headers=[
                param[XAmzTargetListAvailableZonesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_available_zones_error_mapper,
            request_options=request_options,
        )

    async def modify_backup_attributes(
        self,
        x_amz_target: XAmzTargetModifyBackupAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyBackupAttributesErrorBody]:
        """Modifies attributes for CloudHSM backup. Cross-account use: No. You cannot perform this operation on an
        CloudHSM backup in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyBackupAttributes"),
            headers=[
                param[XAmzTargetModifyBackupAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_backup_attributes_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or overwrites one or more tags for the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the specified tag or tags from the specified CloudHSM cluster. Cross-account use: No. You cannot
        perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
