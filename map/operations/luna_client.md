<!-- Generated file — do not edit; regenerated with the SDK. -->

# LunaClient — operations

Accessor: `client.luna_client` · Source: `amazon_cloudhsm/apis/luna_client.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.luna_client.create_luna_client

- **Route**: `POST /#CreateLunaClient`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def create_luna_client(x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLunaClientErrorBody]`
- **Error**: `CreateLunaClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmLunaClientApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_luna_client_api.py` |
| `CreateLunaClientErrorBody` | `amazon_cloudhsm/errors/create_luna_client_error.py` |

### client.luna_client.delete_luna_client

- **Route**: `POST /#DeleteLunaClient`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def delete_luna_client(x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLunaClientErrorBody]`
- **Error**: `DeleteLunaClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLunaClientOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_delete_luna_client.py` |
| `DeleteLunaClientErrorBody` | `amazon_cloudhsm/errors/delete_luna_client_error.py` |

### client.luna_client.describe_luna_client

- **Route**: `POST /#DescribeLunaClient`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def describe_luna_client(x_amz_target: XAmzTargetDescribeLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLunaClientErrorBody]`
- **Error**: `DescribeLunaClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeLunaClientOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_describe_luna_client.py` |
| `DescribeLunaClientErrorBody` | `amazon_cloudhsm/errors/describe_luna_client_error.py` |

### client.luna_client.list_luna_clients

- **Route**: `POST /#ListLunaClients`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def list_luna_clients(x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLunaClientsErrorBody]`
- **Error**: `ListLunaClientsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLunaClientsOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_luna_clients.py` |
| `ListLunaClientsErrorBody` | `amazon_cloudhsm/errors/list_luna_clients_error.py` |

### client.luna_client.modify_luna_client

- **Route**: `POST /#ModifyLunaClient`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def modify_luna_client(x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyLunaClientErrorBody]`
- **Error**: `ModifyLunaClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyLunaClientOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_modify_luna_client.py` |
| `ModifyLunaClientErrorBody` | `amazon_cloudhsm/errors/modify_luna_client_error.py` |

