# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudhsmClient](amazon_cloudhsm/client.py)

## BackupApi

> Source: [BackupApi](amazon_cloudhsm/apis/backup_api.py)

<details>
<summary><code>def delete_backup(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified CloudHSM backup. A backup can be restored up to 7 days after the DeleteBackup request is made. For more information on restoring a backup, see RestoreBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backup_api.with_raw_response.delete_backup(XAmzTarget.BALDR_API_SERVICE_DELETE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackupErrorBody
```

**Async**

```python
result = await async_client.backup_api.with_raw_response.delete_backup(XAmzTarget.BALDR_API_SERVICE_DELETE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cloudhsm/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteBackupErrorBody](amazon_cloudhsm/errors/delete_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBackupErrorBody](amazon_cloudhsm/errors/delete_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_backups(x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBackupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about backups of CloudHSM clusters. Lists either the backups you own or the backups shared with you when the Shared parameter is true. This is a paginated operation, which means that each response might contain only a subset of all the backups. When the response contains only a subset of backups, it includes a NextToken value. Use this value in a subsequent DescribeBackups request to get more backups. When you receive a response with no NextToken (or an empty or null value), that means there are no more backups to get. Cross-account use: Yes. Customers can describe backups in other Amazon Web Services accounts that are shared with them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backup_api.with_raw_response.describe_backups(
    XAmzTargetDescribeBackups.BALDR_API_SERVICE_DESCRIBE_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupsErrorBody
```

**Async**

```python
result = await async_client.backup_api.with_raw_response.describe_backups(
    XAmzTargetDescribeBackups.BALDR_API_SERVICE_DESCRIBE_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBackupsOrStr](amazon_cloudhsm/models/enums/x_amz_target_describe_backups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DescribeBackupsErrorBody](amazon_cloudhsm/errors/describe_backups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBackupsErrorBody](amazon_cloudhsm/errors/describe_backups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_backup(x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores a specified CloudHSM backup that is in the PENDING_DELETION state. For more information on deleting a backup, see DeleteBackup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backup_api.with_raw_response.restore_backup(XAmzTargetRestoreBackup.BALDR_API_SERVICE_RESTORE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreBackupErrorBody
```

**Async**

```python
result = await async_client.backup_api.with_raw_response.restore_backup(
    XAmzTargetRestoreBackup.BALDR_API_SERVICE_RESTORE_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreBackupOrStr](amazon_cloudhsm/models/enums/x_amz_target_restore_backup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [RestoreBackupErrorBody](amazon_cloudhsm/errors/restore_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreBackupErrorBody](amazon_cloudhsm/errors/restore_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClusterApi

> Source: [ClusterApi](amazon_cloudhsm/apis/cluster_api.py)

<details>
<summary><code>def create_cluster(x_amz_target: XAmzTargetAmazonCloudHsmClusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new CloudHSM cluster. Cross-account use: Yes. To perform this operation with an CloudHSM backup in a different AWS account, specify the full backup ARN in the value of the SourceBackupId parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.create_cluster(
    XAmzTargetAmazonCloudHsmClusterApi.BALDR_API_SERVICE_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.create_cluster(
    XAmzTargetAmazonCloudHsmClusterApi.BALDR_API_SERVICE_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmClusterApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_cluster_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [CreateClusterErrorBody](amazon_cloudhsm/errors/create_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateClusterErrorBody](amazon_cloudhsm/errors/create_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified CloudHSM cluster. Before you can delete a cluster, you must delete all HSMs in the cluster. To see if the cluster contains any HSMs, use DescribeClusters. To delete an HSM, use DeleteHsm. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.delete_cluster(XAmzTargetDeleteCluster.BALDR_API_SERVICE_DELETE_CLUSTER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.delete_cluster(
    XAmzTargetDeleteCluster.BALDR_API_SERVICE_DELETE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteClusterOrStr](amazon_cloudhsm/models/enums/x_amz_target_delete_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteClusterErrorBody](amazon_cloudhsm/errors/delete_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteClusterErrorBody](amazon_cloudhsm/errors/delete_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about CloudHSM clusters. This is a paginated operation, which means that each response might contain only a subset of all the clusters. When the response contains only a subset of clusters, it includes a NextToken value. Use this value in a subsequent DescribeClusters request to get more clusters. When you receive a response with no NextToken (or an empty or null value), that means there are no more clusters to get. Cross-account use: No. You cannot perform this operation on CloudHSM clusters in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.BALDR_API_SERVICE_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.BALDR_API_SERVICE_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeClustersOrStr](amazon_cloudhsm/models/enums/x_amz_target_describe_clusters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DescribeClustersErrorBody](amazon_cloudhsm/errors/describe_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeClustersErrorBody](amazon_cloudhsm/errors/describe_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_cluster(x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.modify_cluster(XAmzTargetModifyCluster.BALDR_API_SERVICE_MODIFY_CLUSTER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.modify_cluster(
    XAmzTargetModifyCluster.BALDR_API_SERVICE_MODIFY_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyClusterOrStr](amazon_cloudhsm/models/enums/x_amz_target_modify_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ModifyClusterErrorBody](amazon_cloudhsm/errors/modify_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyClusterErrorBody](amazon_cloudhsm/errors/modify_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hapg

> Source: [Hapg](amazon_cloudhsm/apis/hapg.py)

<details>
<summary><code>def create_hapg(x_amz_target: XAmzTargetAmazonCloudHsmHapgApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateHapgErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Creates a high-availability partition group. A high-availability partition group is a group of partitions that spans multiple physical HSMs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hapg.with_raw_response.create_hapg(
    XAmzTargetAmazonCloudHsmHapgApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_HAPG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHapgErrorBody
```

**Async**

```python
result = await async_client.hapg.with_raw_response.create_hapg(
    XAmzTargetAmazonCloudHsmHapgApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_HAPG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHapgErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmHapgApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_hapg_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [CreateHapgErrorBody](amazon_cloudhsm/errors/create_hapg_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateHapgErrorBody](amazon_cloudhsm/errors/create_hapg_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_hapg(x_amz_target: XAmzTargetDeleteHapgOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteHapgErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Deletes a high-availability partition group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hapg.with_raw_response.delete_hapg(XAmzTargetDeleteHapg.CLOUD_HSM_FRONTEND_SERVICE_DELETE_HAPG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteHapgErrorBody
```

**Async**

```python
result = await async_client.hapg.with_raw_response.delete_hapg(
    XAmzTargetDeleteHapg.CLOUD_HSM_FRONTEND_SERVICE_DELETE_HAPG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteHapgErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteHapgOrStr](amazon_cloudhsm/models/enums/x_amz_target_delete_hapg.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteHapgErrorBody](amazon_cloudhsm/errors/delete_hapg_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteHapgErrorBody](amazon_cloudhsm/errors/delete_hapg_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_hapg(x_amz_target: XAmzTargetDescribeHapgOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeHapgErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Retrieves information about a high-availability partition group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hapg.with_raw_response.describe_hapg(XAmzTargetDescribeHapg.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HAPG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHapgErrorBody
```

**Async**

```python
result = await async_client.hapg.with_raw_response.describe_hapg(
    XAmzTargetDescribeHapg.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HAPG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHapgErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeHapgOrStr](amazon_cloudhsm/models/enums/x_amz_target_describe_hapg.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DescribeHapgErrorBody](amazon_cloudhsm/errors/describe_hapg_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeHapgErrorBody](amazon_cloudhsm/errors/describe_hapg_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hapgs(x_amz_target: XAmzTargetListHapgsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListHapgsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Lists the high-availability partition groups for the account. This operation supports pagination with the use of the NextToken member. If more results are available, the NextToken member of the response contains a token that you pass in the next call to ListHapgs to retrieve the next set of items.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hapg.with_raw_response.list_hapgs(XAmzTargetListHapgs.CLOUD_HSM_FRONTEND_SERVICE_LIST_HAPGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHapgsErrorBody
```

**Async**

```python
result = await async_client.hapg.with_raw_response.list_hapgs(XAmzTargetListHapgs.CLOUD_HSM_FRONTEND_SERVICE_LIST_HAPGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHapgsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListHapgsOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_hapgs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListHapgsErrorBody](amazon_cloudhsm/errors/list_hapgs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListHapgsErrorBody](amazon_cloudhsm/errors/list_hapgs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_hapg(x_amz_target: XAmzTargetModifyHapgOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyHapgErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Modifies an existing high-availability partition group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hapg.with_raw_response.modify_hapg(XAmzTargetModifyHapg.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_HAPG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyHapgErrorBody
```

**Async**

```python
result = await async_client.hapg.with_raw_response.modify_hapg(
    XAmzTargetModifyHapg.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_HAPG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyHapgErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyHapgOrStr](amazon_cloudhsm/models/enums/x_amz_target_modify_hapg.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ModifyHapgErrorBody](amazon_cloudhsm/errors/modify_hapg_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyHapgErrorBody](amazon_cloudhsm/errors/modify_hapg_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HsmApi

> Source: [HsmApi](amazon_cloudhsm/apis/hsm_api.py)

<details>
<summary><code>def create_hsm(x_amz_target: XAmzTargetAmazonCloudHsmHsmApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateHsmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Creates an uninitialized HSM instance. There is an upfront fee charged for each HSM instance that you create with the CreateHsm operation. If you accidentally provision an HSM and want to request a refund, delete the instance using the DeleteHsm operation, go to the AWS Support Center, create a new case, and select Account and Billing Support. It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to RUNNING.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hsm_api.with_raw_response.create_hsm(
    XAmzTargetAmazonCloudHsmHsmApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_HSM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHsmErrorBody
```

**Async**

```python
result = await async_client.hsm_api.with_raw_response.create_hsm(
    XAmzTargetAmazonCloudHsmHsmApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_HSM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateHsmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmHsmApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_hsm_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [CreateHsmErrorBody](amazon_cloudhsm/errors/create_hsm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateHsmErrorBody](amazon_cloudhsm/errors/create_hsm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_hsm(x_amz_target: XAmzTargetDeleteHsmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteHsmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hsm_api.with_raw_response.delete_hsm(XAmzTargetDeleteHsm.CLOUD_HSM_FRONTEND_SERVICE_DELETE_HSM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteHsmErrorBody
```

**Async**

```python
result = await async_client.hsm_api.with_raw_response.delete_hsm(
    XAmzTargetDeleteHsm.CLOUD_HSM_FRONTEND_SERVICE_DELETE_HSM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteHsmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteHsmOrStr](amazon_cloudhsm/models/enums/x_amz_target_delete_hsm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteHsmErrorBody](amazon_cloudhsm/errors/delete_hsm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteHsmErrorBody](amazon_cloudhsm/errors/delete_hsm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_hsm(x_amz_target: XAmzTargetDescribeHsmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeHsmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hsm_api.with_raw_response.describe_hsm(XAmzTargetDescribeHsm.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HSM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHsmErrorBody
```

**Async**

```python
result = await async_client.hsm_api.with_raw_response.describe_hsm(
    XAmzTargetDescribeHsm.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_HSM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeHsmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeHsmOrStr](amazon_cloudhsm/models/enums/x_amz_target_describe_hsm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DescribeHsmErrorBody](amazon_cloudhsm/errors/describe_hsm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeHsmErrorBody](amazon_cloudhsm/errors/describe_hsm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hsms(x_amz_target: XAmzTargetListHsmsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListHsmsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Retrieves the identifiers of all of the HSMs provisioned for the current customer. This operation supports pagination with the use of the NextToken member. If more results are available, the NextToken member of the response contains a token that you pass in the next call to ListHsms to retrieve the next set of items.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hsm_api.with_raw_response.list_hsms(XAmzTargetListHsms.CLOUD_HSM_FRONTEND_SERVICE_LIST_HSMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHsmsErrorBody
```

**Async**

```python
result = await async_client.hsm_api.with_raw_response.list_hsms(XAmzTargetListHsms.CLOUD_HSM_FRONTEND_SERVICE_LIST_HSMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListHsmsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListHsmsOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_hsms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListHsmsErrorBody](amazon_cloudhsm/errors/list_hsms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListHsmsErrorBody](amazon_cloudhsm/errors/list_hsms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_hsm(x_amz_target: XAmzTargetModifyHsmOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyHsmErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Modifies an HSM. This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service is configured for high availability, and consider executing this operation during a maintenance window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.hsm_api.with_raw_response.modify_hsm(XAmzTargetModifyHsm.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_HSM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyHsmErrorBody
```

**Async**

```python
result = await async_client.hsm_api.with_raw_response.modify_hsm(
    XAmzTargetModifyHsm.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_HSM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyHsmErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyHsmOrStr](amazon_cloudhsm/models/enums/x_amz_target_modify_hsm.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ModifyHsmErrorBody](amazon_cloudhsm/errors/modify_hsm_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyHsmErrorBody](amazon_cloudhsm/errors/modify_hsm_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LunaClient

> Source: [LunaClient](amazon_cloudhsm/apis/luna_client.py)

<details>
<summary><code>def create_luna_client(x_amz_target: XAmzTargetAmazonCloudHsmLunaClientApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLunaClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Creates an HSM client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.luna_client.with_raw_response.create_luna_client(
    XAmzTargetAmazonCloudHsmLunaClientApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLunaClientErrorBody
```

**Async**

```python
result = await async_client.luna_client.with_raw_response.create_luna_client(
    XAmzTargetAmazonCloudHsmLunaClientApi.CLOUD_HSM_FRONTEND_SERVICE_CREATE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLunaClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmLunaClientApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_luna_client_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [CreateLunaClientErrorBody](amazon_cloudhsm/errors/create_luna_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLunaClientErrorBody](amazon_cloudhsm/errors/create_luna_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_luna_client(x_amz_target: XAmzTargetDeleteLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLunaClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Deletes a client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.luna_client.with_raw_response.delete_luna_client(
    XAmzTargetDeleteLunaClient.CLOUD_HSM_FRONTEND_SERVICE_DELETE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLunaClientErrorBody
```

**Async**

```python
result = await async_client.luna_client.with_raw_response.delete_luna_client(
    XAmzTargetDeleteLunaClient.CLOUD_HSM_FRONTEND_SERVICE_DELETE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLunaClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLunaClientOrStr](amazon_cloudhsm/models/enums/x_amz_target_delete_luna_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteLunaClientErrorBody](amazon_cloudhsm/errors/delete_luna_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLunaClientErrorBody](amazon_cloudhsm/errors/delete_luna_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_luna_client(x_amz_target: XAmzTargetDescribeLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLunaClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Retrieves information about an HSM client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.luna_client.with_raw_response.describe_luna_client(
    XAmzTargetDescribeLunaClient.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLunaClientErrorBody
```

**Async**

```python
result = await async_client.luna_client.with_raw_response.describe_luna_client(
    XAmzTargetDescribeLunaClient.CLOUD_HSM_FRONTEND_SERVICE_DESCRIBE_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLunaClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLunaClientOrStr](amazon_cloudhsm/models/enums/x_amz_target_describe_luna_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DescribeLunaClientErrorBody](amazon_cloudhsm/errors/describe_luna_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLunaClientErrorBody](amazon_cloudhsm/errors/describe_luna_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_luna_clients(x_amz_target: XAmzTargetListLunaClientsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLunaClientsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Lists all of the clients. This operation supports pagination with the use of the NextToken member. If more results are available, the NextToken member of the response contains a token that you pass in the next call to ListLunaClients to retrieve the next set of items.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.luna_client.with_raw_response.list_luna_clients(
    XAmzTargetListLunaClients.CLOUD_HSM_FRONTEND_SERVICE_LIST_LUNA_CLIENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLunaClientsErrorBody
```

**Async**

```python
result = await async_client.luna_client.with_raw_response.list_luna_clients(
    XAmzTargetListLunaClients.CLOUD_HSM_FRONTEND_SERVICE_LIST_LUNA_CLIENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLunaClientsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLunaClientsOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_luna_clients.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListLunaClientsErrorBody](amazon_cloudhsm/errors/list_luna_clients_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLunaClientsErrorBody](amazon_cloudhsm/errors/list_luna_clients_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_luna_client(x_amz_target: XAmzTargetModifyLunaClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyLunaClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Modifies the certificate used by the client. This action can potentially start a workflow to install the new certificate on the client's HSMs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.luna_client.with_raw_response.modify_luna_client(
    XAmzTargetModifyLunaClient.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLunaClientErrorBody
```

**Async**

```python
result = await async_client.luna_client.with_raw_response.modify_luna_client(
    XAmzTargetModifyLunaClient.CLOUD_HSM_FRONTEND_SERVICE_MODIFY_LUNA_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLunaClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyLunaClientOrStr](amazon_cloudhsm/models/enums/x_amz_target_modify_luna_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ModifyLunaClientErrorBody](amazon_cloudhsm/errors/modify_luna_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyLunaClientErrorBody](amazon_cloudhsm/errors/modify_luna_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloudhsm/apis/operations.py)

<details>
<summary><code>def copy_backup_to_region(x_amz_target: XAmzTargetAmazonCloudHsmOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyBackupToRegionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copy an CloudHSM cluster backup to a different region. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_backup_to_region(
    XAmzTargetAmazonCloudHsmOperationsApi.BALDR_API_SERVICE_COPY_BACKUP_TO_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyBackupToRegionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_backup_to_region(
    XAmzTargetAmazonCloudHsmOperationsApi.BALDR_API_SERVICE_COPY_BACKUP_TO_REGION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyBackupToRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmOperationsApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [CopyBackupToRegionErrorBody](amazon_cloudhsm/errors/copy_backup_to_region_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyBackupToRegionErrorBody](amazon_cloudhsm/errors/copy_backup_to_region_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_config(x_amz_target: XAmzTargetGetConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Gets the configuration files necessary to connect to all high availability partition groups the client is associated with.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_config(XAmzTargetGetConfig.CLOUD_HSM_FRONTEND_SERVICE_GET_CONFIG)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_config(
    XAmzTargetGetConfig.CLOUD_HSM_FRONTEND_SERVICE_GET_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetConfigOrStr](amazon_cloudhsm/models/enums/x_amz_target_get_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [GetConfigErrorBody](amazon_cloudhsm/errors/get_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetConfigErrorBody](amazon_cloudhsm/errors/get_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initialize_cluster(x_amz_target: XAmzTargetInitializeClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, InitializeClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Claims an CloudHSM cluster by submitting the cluster certificate issued by your issuing certificate authority (CA) and the CA's root certificate. Before you can claim a cluster, you must sign the cluster's certificate signing request (CSR) with your issuing CA. To get the cluster's CSR, use DescribeClusters. Cross-account use: No. You cannot perform this operation on an CloudHSM cluster in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.initialize_cluster(
    XAmzTargetInitializeCluster.BALDR_API_SERVICE_INITIALIZE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitializeClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.initialize_cluster(
    XAmzTargetInitializeCluster.BALDR_API_SERVICE_INITIALIZE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitializeClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInitializeClusterOrStr](amazon_cloudhsm/models/enums/x_amz_target_initialize_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [InitializeClusterErrorBody](amazon_cloudhsm/errors/initialize_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[InitializeClusterErrorBody](amazon_cloudhsm/errors/initialize_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_available_zones(x_amz_target: XAmzTargetListAvailableZonesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAvailableZonesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Lists the Availability Zones that have available AWS CloudHSM capacity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_available_zones(
    XAmzTargetListAvailableZones.CLOUD_HSM_FRONTEND_SERVICE_LIST_AVAILABLE_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAvailableZonesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_available_zones(
    XAmzTargetListAvailableZones.CLOUD_HSM_FRONTEND_SERVICE_LIST_AVAILABLE_ZONES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAvailableZonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAvailableZonesOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_available_zones.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListAvailableZonesErrorBody](amazon_cloudhsm/errors/list_available_zones_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAvailableZonesErrorBody](amazon_cloudhsm/errors/list_available_zones_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_backup_attributes(x_amz_target: XAmzTargetModifyBackupAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyBackupAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies attributes for CloudHSM backup. Cross-account use: No. You cannot perform this operation on an CloudHSM backup in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_backup_attributes(
    XAmzTargetModifyBackupAttributes.BALDR_API_SERVICE_MODIFY_BACKUP_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyBackupAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_backup_attributes(
    XAmzTargetModifyBackupAttributes.BALDR_API_SERVICE_MODIFY_BACKUP_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyBackupAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyBackupAttributesOrStr](amazon_cloudhsm/models/enums/x_amz_target_modify_backup_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ModifyBackupAttributesErrorBody](amazon_cloudhsm/errors/modify_backup_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyBackupAttributesErrorBody](amazon_cloudhsm/errors/modify_backup_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or overwrites one or more tags for the specified CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.BALDR_API_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.BALDR_API_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cloudhsm/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [TagResourceErrorBody](amazon_cloudhsm/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_cloudhsm/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tag or tags from the specified CloudHSM cluster. Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.BALDR_API_SERVICE_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.BALDR_API_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cloudhsm/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_cloudhsm/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_cloudhsm/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcePolicy

> Source: [ResourcePolicy](amazon_cloudhsm/apis/resource_policy.py)

<details>
<summary><code>def delete_resource_policy(x_amz_target: XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an CloudHSM resource policy. Deleting a resource policy will result in the resource being unshared and removed from any RAM resource shares. Deleting the resource policy attached to a backup will not impact any clusters created from that backup. Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.delete_resource_policy(
    XAmzTargetAmazonCloudHsmResourcePolicyApi.BALDR_API_SERVICE_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.delete_resource_policy(
    XAmzTargetAmazonCloudHsmResourcePolicyApi.BALDR_API_SERVICE_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmResourcePolicyApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_resource_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [DeleteResourcePolicyErrorBody](amazon_cloudhsm/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_cloudhsm/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource policy document attached to a given resource. Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.BALDR_API_SERVICE_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.BALDR_API_SERVICE_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourcePolicyOrStr](amazon_cloudhsm/models/enums/x_amz_target_get_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [GetResourcePolicyErrorBody](amazon_cloudhsm/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_cloudhsm/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an CloudHSM resource policy. A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your CloudHSM resources. The following resources support CloudHSM resource policies: Backup - The resource policy allows you to describe the backup and restore a cluster from the backup in another Amazon Web Services account. In order to share a backup, it must be in a 'READY' state and you must own it. While you can share a backup using the CloudHSM PutResourcePolicy operation, we recommend using Resource Access Manager (RAM) instead. Using RAM provides multiple benefits as it creates the policy for you, allows multiple resources to be shared at one time, and increases the discoverability of shared resources. If you use PutResourcePolicy and want consumers to be able to describe the backups you share with them, you must promote the backup to a standard RAM Resource Share using the RAM PromoteResourceShareCreatedFromPolicy API operation. For more information, see Working with shared backups in the CloudHSM User Guide Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policy.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.BALDR_API_SERVICE_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policy.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.BALDR_API_SERVICE_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_cloudhsm/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [PutResourcePolicyErrorBody](amazon_cloudhsm/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_cloudhsm/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_cloudhsm/apis/tag_api.py)

<details>
<summary><code>def add_tags_to_resource(x_amz_target: XAmzTargetAmazonCloudHsmTagApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Adds or overwrites one or more tags for the specified AWS CloudHSM resource. Each tag consists of a key and a value. Tag keys must be unique to each resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.add_tags_to_resource(
    XAmzTargetAmazonCloudHsmTagApi.CLOUD_HSM_FRONTEND_SERVICE_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.add_tags_to_resource(
    XAmzTargetAmazonCloudHsmTagApi.CLOUD_HSM_FRONTEND_SERVICE_ADD_TAGS_TO_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCloudHsmTagApiOrStr](amazon_cloudhsm/models/enums/x_amz_target_amazon_cloud_hsm_tag_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_cloudhsm/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_cloudhsm/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags(x_amz_target: XAmzTargetListTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of tags for the specified CloudHSM cluster. This is a paginated operation, which means that each response might contain only a subset of all the tags. When the response contains only a subset of tags, it includes a NextToken value. Use this value in a subsequent ListTags request to get more tags. When you receive a response with no NextToken (or an empty or null value), that means there are no more tags to get. Cross-account use: No. You cannot perform this operation on an CloudHSM resource in a different Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags(XAmzTargetListTags.BALDR_API_SERVICE_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags(XAmzTargetListTags.BALDR_API_SERVICE_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListTagsErrorBody](amazon_cloudhsm/errors/list_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsErrorBody](amazon_cloudhsm/errors/list_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Returns a list of all tags for the specified AWS CloudHSM resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.CLOUD_HSM_FRONTEND_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.CLOUD_HSM_FRONTEND_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cloudhsm/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_cloudhsm/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_cloudhsm/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(x_amz_target: XAmzTargetRemoveTagsFromResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is documentation for AWS CloudHSM Classic. For more information, see AWS CloudHSM Classic FAQs, the AWS CloudHSM Classic User Guide, and the AWS CloudHSM Classic API Reference. For information about the current version of AWS CloudHSM, see AWS CloudHSM, the AWS CloudHSM User Guide, and the AWS CloudHSM API Reference. Removes one or more tags from the specified AWS CloudHSM resource. To remove a tag, specify only the tag key to remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.CLOUD_HSM_FRONTEND_SERVICE_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.remove_tags_from_resource(
    XAmzTargetRemoveTagsFromResource.CLOUD_HSM_FRONTEND_SERVICE_REMOVE_TAGS_FROM_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsFromResourceOrStr](amazon_cloudhsm/models/enums/x_amz_target_remove_tags_from_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudhsm/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudhsm/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_cloudhsm/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_cloudhsm/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudhsm/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

