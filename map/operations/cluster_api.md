<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClusterApi — operations

Accessor: `client.cluster_api` · Source: `amazon_cloudhsm/apis/cluster_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cluster_api.create_cluster

- **Route**: `POST /#CreateCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_cluster(x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCloudHsmClusterApiOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_cluster_api.py` |
| `CreateClusterErrorBody` | `amazon_cloudhsm/errors/create_cluster_error.py` |

### client.cluster_api.delete_cluster

- **Route**: `POST /#DeleteCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteClusterOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_delete_cluster.py` |
| `DeleteClusterErrorBody` | `amazon_cloudhsm/errors/delete_cluster_error.py` |

### client.cluster_api.describe_clusters

- **Route**: `POST /#DescribeClusters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeClustersErrorBody]`
- **Error**: `DescribeClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeClustersOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_describe_clusters.py` |
| `DescribeClustersErrorBody` | `amazon_cloudhsm/errors/describe_clusters_error.py` |

### client.cluster_api.modify_cluster

- **Route**: `POST /#ModifyCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_cluster(x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyClusterErrorBody]`
- **Error**: `ModifyClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyClusterOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_modify_cluster.py` |
| `ModifyClusterErrorBody` | `amazon_cloudhsm/errors/modify_cluster_error.py` |

