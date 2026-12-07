<!-- Generated file — do not edit; regenerated with the SDK. -->

# BackupApi — operations

Accessor: `client.backup_api` · Source: `amazon_cloudhsm/apis/backup_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.backup_api.delete_backup

- **Route**: `POST /#DeleteBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_backup(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBackupErrorBody]`
- **Error**: `DeleteBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cloudhsm/models/enums/x_amz_target.py` |
| `DeleteBackupErrorBody` | `amazon_cloudhsm/errors/delete_backup_error.py` |

### client.backup_api.describe_backups

- **Route**: `POST /#DescribeBackups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_backups(x_amz_target: XAmzTargetDescribeBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBackupsErrorBody]`
- **Error**: `DescribeBackupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBackupsOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_describe_backups.py` |
| `DescribeBackupsErrorBody` | `amazon_cloudhsm/errors/describe_backups_error.py` |

### client.backup_api.restore_backup

- **Route**: `POST /#RestoreBackup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_backup(x_amz_target: XAmzTargetRestoreBackupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreBackupErrorBody]`
- **Error**: `RestoreBackupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreBackupOrStr` | `amazon_cloudhsm/models/enums/x_amz_target_restore_backup.py` |
| `RestoreBackupErrorBody` | `amazon_cloudhsm/errors/restore_backup_error.py` |

