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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..errors.describe_clusters_error import DescribeClustersErrorBody, describe_clusters_error_mapper
from ..errors.modify_cluster_error import ModifyClusterErrorBody, modify_cluster_error_mapper
from ..models.enums.x_amz_target_amazon_cloud_hsm_cluster_api import XAmzTargetAmazonCloudHsmClusterApiOrStr
from ..models.enums.x_amz_target_delete_cluster import XAmzTargetDeleteClusterOrStr
from ..models.enums.x_amz_target_describe_clusters import XAmzTargetDescribeClustersOrStr
from ..models.enums.x_amz_target_modify_cluster import XAmzTargetModifyClusterOrStr
from ..server.server import Server


class ClusterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClusterApiWithRawResponse(client, server, auth)

    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new CloudHSM cluster. Cross-account use: Yes. To perform this operation with an CloudHSM backup in
        a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.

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
        return unwrap(self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the
        cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm.
        Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web
        Services account.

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
        return unwrap(self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about CloudHSM clusters. This is a paginated operation, which means that each response might
        contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a
        NextToken value. Use this value in a subsequent DescribeClusters request to get more clusters. When you receive
        a response with no NextToken (or an empty or null value), that means there are no more clusters to get.
        Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmServiceException;
                CloudHsmTagException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in
        a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ClusterApiWithRawResponse:
        return self._with_raw_response


class AsyncClusterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClusterApiWithRawResponse(client, server, auth)

    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new CloudHSM cluster. Cross-account use: Yes. To perform this operation with an CloudHSM backup in
        a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.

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
        return unwrap(await self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the
        cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm.
        Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web
        Services account.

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
        return unwrap(await self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about CloudHSM clusters. This is a paginated operation, which means that each response might
        contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a
        NextToken value. Use this value in a subsequent DescribeClusters request to get more clusters. When you receive
        a response with no NextToken (or an empty or null value), that means there are no more clusters to get.
        Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmServiceException;
                CloudHsmTagException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_clusters(x_amz_target, request_options=request_options))

    async def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in
        a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmAccessDeniedException; CloudHsmInvalidRequestException; CloudHsmResourceNotFoundException;
                CloudHsmServiceException CloudHsmInternalFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClusterApiWithRawResponse:
        return self._with_raw_response


class ClusterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a new CloudHSM cluster. Cross-account use: Yes. To perform this operation with an CloudHSM backup in
        a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonCloudHsmClusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the
        cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm.
        Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Gets information about CloudHSM clusters. This is a paginated operation, which means that each response might
        contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a
        NextToken value. Use this value in a subsequent DescribeClusters request to get more clusters. When you receive
        a response with no NextToken (or an empty or null value), that means there are no more clusters to get.
        Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyClusterErrorBody]:
        """Modifies CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in
        a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyCluster"),
            headers=[
                param[XAmzTargetModifyClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncClusterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a new CloudHSM cluster. Cross-account use: Yes. To perform this operation with an CloudHSM backup in
        a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[
                param[XAmzTargetAmazonCloudHsmClusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster(
        self, x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the
        cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm.
        Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetDeleteClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_clusters(
        self, x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClustersErrorBody]:
        """Gets information about CloudHSM clusters. This is a paginated operation, which means that each response might
        contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a
        NextToken value. Use this value in a subsequent DescribeClusters request to get more clusters. When you receive
        a response with no NextToken (or an empty or null value), that means there are no more clusters to get.
        Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services
        account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeClusters"),
            headers=[
                param[XAmzTargetDescribeClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_clusters_error_mapper,
            request_options=request_options,
        )

    async def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyClusterErrorBody]:
        """Modifies CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in
        a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ModifyCluster"),
            headers=[
                param[XAmzTargetModifyClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_cluster_error_mapper,
            request_options=request_options,
        )
