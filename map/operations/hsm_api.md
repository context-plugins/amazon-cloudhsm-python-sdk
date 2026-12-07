<!-- Generated file — do not edit; regenerated with the SDK. -->

# HsmApi — operations

Accessor: `client.hsm_api` · Source: `amazon_cloudhsm/apis/hsm_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hsm_api.create_hsm

- **Route**: `POST /#CreateHsm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def create_hsm(x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateHsmErrorBody]`
- **Error**: `CreateHsmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmHsmApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_hsm_api.py` |
| `CreateHsmErrorBody` | `amazon_cloudhsm/errors/create_hsm_error.py` |

### client.hsm_api.delete_hsm

- **Route**: `POST /#DeleteHsm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def delete_hsm(x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteHsmErrorBody]`
- **Error**: `DeleteHsmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteHsmOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_delete_hsm.py` |
| `DeleteHsmErrorBody` | `amazon_cloudhsm/errors/delete_hsm_error.py` |

### client.hsm_api.describe_hsm

- **Route**: `POST /#DescribeHsm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def describe_hsm(x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeHsmErrorBody]`
- **Error**: `DescribeHsmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeHsmOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_describe_hsm.py` |
| `DescribeHsmErrorBody` | `amazon_cloudhsm/errors/describe_hsm_error.py` |

### client.hsm_api.list_hsms

- **Route**: `POST /#ListHsms`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def list_hsms(x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListHsmsErrorBody]`
- **Error**: `ListHsmsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListHsmsOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_hsms.py` |
| `ListHsmsErrorBody` | `amazon_cloudhsm/errors/list_hsms_error.py` |

### client.hsm_api.modify_hsm

- **Route**: `POST /#ModifyHsm`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def modify_hsm(x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyHsmErrorBody]`
- **Error**: `ModifyHsmErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyHsmOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_modify_hsm.py` |
| `ModifyHsmErrorBody` | `amazon_cloudhsm/errors/modify_hsm_error.py` |

