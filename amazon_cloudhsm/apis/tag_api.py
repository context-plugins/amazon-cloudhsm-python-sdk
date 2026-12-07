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
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.list_tags_error import ListTagsErrorBody, list_tags_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cloud_hsm_tag_api import XAmzTargetAmazonCloudHsmTagApiOrStr
from ..models.enums.x_amz_target_list_tags import XAmzTargetListTagsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_remove_tags_from_resource import XAmzTargetRemoveTagsFromResourceOrStr
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Adds
        or overwrites one or more tags for the specified AWS CloudHSM resource. Each tag consists of a key and a value.
        Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of tags for the specified CloudHSM cluster. This is a paginated operation, which means that each
        response might contain only a subset of all the tags. When the response contains only a subset of tags, it
        includes a NextToken value. Use this value in a subsequent ListTags request to get more tags. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more tags to get. Cross-account
        use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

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
        return unwrap(self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Returns a list of all tags for the specified AWS CloudHSM resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Removes one or more tags from the specified AWS CloudHSM resource. To remove a tag, specify only the tag key to
        remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def add_tags_to_resource(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Adds
        or overwrites one or more tags for the specified AWS CloudHSM resource. Each tag consists of a key and a value.
        Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(x_amz_target, request_options=request_options))

    async def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of tags for the specified CloudHSM cluster. This is a paginated operation, which means that each
        response might contain only a subset of all the tags. When the response contains only a subset of tags, it
        includes a NextToken value. Use this value in a subsequent ListTags request to get more tags. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more tags to get. Cross-account
        use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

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
        return unwrap(await self._with_raw_response.list_tags(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Returns a list of all tags for the specified AWS CloudHSM resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Removes one or more tags from the specified AWS CloudHSM resource. To remove a tag, specify only the tag key to
        remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CloudHsmInternalException CloudHsmServiceException; InvalidRequestException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_tags_from_resource(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_resource(
        self, x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Adds
        or overwrites one or more tags for the specified AWS CloudHSM resource. Each tag consists of a key and a value.
        Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#AddTagsToResource"),
            headers=[
                param[XAmzTargetAmazonCloudHsmTagApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsErrorBody]:
        """Gets a list of tags for the specified CloudHSM cluster. This is a paginated operation, which means that each
        response might contain only a subset of all the tags. When the response contains only a subset of tags, it
        includes a NextToken value. Use this value in a subsequent ListTags request to get more tags. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more tags to get. Cross-account
        use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTags"),
            headers=[
                param[XAmzTargetListTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Returns a list of all tags for the specified AWS CloudHSM resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Removes one or more tags from the specified AWS CloudHSM resource. To remove a tag, specify only the tag key to
        remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_resource(
        self,
        x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Adds
        or overwrites one or more tags for the specified AWS CloudHSM resource. Each tag consists of a key and a value.
        Tag keys must be unique to each resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#AddTagsToResource"),
            headers=[
                param[XAmzTargetAmazonCloudHsmTagApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags(
        self, x_amz_target: XAmzTargetListTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsErrorBody]:
        """Gets a list of tags for the specified CloudHSM cluster. This is a paginated operation, which means that each
        response might contain only a subset of all the tags. When the response contains only a subset of tags, it
        includes a NextToken value. Use this value in a subsequent ListTags request to get more tags. When you receive a
        response with no NextToken (or an empty or null value), that means there are no more tags to get. Cross-account
        use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTags"),
            headers=[
                param[XAmzTargetListTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Returns a list of all tags for the specified AWS CloudHSM resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS
        CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current
        version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference.
        Removes one or more tags from the specified AWS CloudHSM resource. To remove a tag, specify only the tag key to
        remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cloud_hsm_hapg_api("/#RemoveTagsFromResource"),
            headers=[
                param[XAmzTargetRemoveTagsFromResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )
