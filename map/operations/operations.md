<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloudhsm/apis/operations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.copy_backup_to_region

- **Route**: `POST /#CopyBackupToRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_backup_to_region(x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyBackupToRegionErrorBody]`
- **Error**: `CopyBackupToRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmOperationsApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_operations_api.py` |
| `CopyBackupToRegionErrorBody` | `amazon_cloudhsm/errors/copy_backup_to_region_error.py` |

### client.operations.get_config

- **Route**: `POST /#GetConfig`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def get_config(x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetConfigErrorBody]`
- **Error**: `GetConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetConfigOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_get_config.py` |
| `GetConfigErrorBody` | `amazon_cloudhsm/errors/get_config_error.py` |

### client.operations.initialize_cluster

- **Route**: `POST /#InitializeCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def initialize_cluster(x_amz_target: XAmzTargetInitializeClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InitializeClusterErrorBody]`
- **Error**: `InitializeClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInitializeClusterOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_initialize_cluster.py` |
| `InitializeClusterErrorBody` | `amazon_cloudhsm/errors/initialize_cluster_error.py` |

### client.operations.list_available_zones

- **Route**: `POST /#ListAvailableZones`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cloud_hsm_hapg_api`
- **Signature**: `def list_available_zones(x_amz_target: XAmzTargetListAvailableZonesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAvailableZonesErrorBody]`
- **Error**: `ListAvailableZonesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAvailableZonesOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_list_available_zones.py` |
| `ListAvailableZonesErrorBody` | `amazon_cloudhsm/errors/list_available_zones_error.py` |

### client.operations.modify_backup_attributes

- **Route**: `POST /#ModifyBackupAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_backup_attributes(x_amz_target: XAmzTargetModifyBackupAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyBackupAttributesErrorBody]`
- **Error**: `ModifyBackupAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyBackupAttributesOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_modify_backup_attributes.py` |
| `ModifyBackupAttributesErrorBody` | `amazon_cloudhsm/errors/modify_backup_attributes_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_cloudhsm/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_cloudhsm/errors/untag_resource_error.py` |

