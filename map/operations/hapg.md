<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hapg — operations

Accessor: `client.hapg` · Source: `amazon_cloudhsm/apis/hapg.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hapg.create_hapg

- **Route**: `POST /#CreateHapg`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def create_hapg(x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateHapgErrorBody]`
- **Error**: `CreateHapgErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmHapgApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_hapg_api.py` |
| `CreateHapgErrorBody` | `amazon_cloudhsm/errors/create_hapg_error.py` |

### client.hapg.delete_hapg

- **Route**: `POST /#DeleteHapg`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def delete_hapg(x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteHapgErrorBody]`
- **Error**: `DeleteHapgErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteHapgOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_delete_hapg.py` |
| `DeleteHapgErrorBody` | `amazon_cloudhsm/errors/delete_hapg_error.py` |

### client.hapg.describe_hapg

- **Route**: `POST /#DescribeHapg`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def describe_hapg(x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeHapgErrorBody]`
- **Error**: `DescribeHapgErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeHapgOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_describe_hapg.py` |
| `DescribeHapgErrorBody` | `amazon_cloudhsm/errors/describe_hapg_error.py` |

### client.hapg.list_hapgs

- **Route**: `POST /#ListHapgs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def list_hapgs(x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListHapgsErrorBody]`
- **Error**: `ListHapgsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListHapgsOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_hapgs.py` |
| `ListHapgsErrorBody` | `amazon_cloudhsm/errors/list_hapgs_error.py` |

### client.hapg.modify_hapg

- **Route**: `POST /#ModifyHapg`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def modify_hapg(x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyHapgErrorBody]`
- **Error**: `ModifyHapgErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyHapgOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_modify_hapg.py` |
| `ModifyHapgErrorBody` | `amazon_cloudhsm/errors/modify_hapg_error.py` |

