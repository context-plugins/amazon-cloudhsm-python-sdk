<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_cloudhsm/apis/tag_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.add_tags_to_resource

- **Route**: `POST /#AddTagsToResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def add_tags_to_resource(x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmTagApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_tag_api.py` |
| `AddTagsToResourceErrorBody` | `amazon_cloudhsm/errors/add_tags_to_resource_error.py` |

### client.tag_api.list_tags

- **Route**: `POST /#ListTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags(x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsErrorBody]`
- **Error**: `ListTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_tags.py` |
| `ListTagsErrorBody` | `amazon_cloudhsm/errors/list_tags_error.py` |

### client.tag_api.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_cloudhsm/errors/list_tags_for_resource_error.py` |

### client.tag_api.remove_tags_from_resource

- **Route**: `POST /#RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsFromResourceOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_remove_tags_from_resource.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_cloudhsm/errors/remove_tags_from_resource_error.py` |

