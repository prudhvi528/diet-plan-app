# Storage Permissions Fix

## Current Issue

The service account needs `storage.buckets.list` permission to list all buckets. This is different from `storage.objects.*` permissions.

## Solution Options

### Option 1: Grant "Storage Admin" Role (Full Access) - Recommended for Development

1. Go to: https://console.cloud.google.com/iam-admin/serviceaccounts?project=diet-plan-app-483103
2. Click on: `vector-search-sa`
3. Click **"Permissions"** tab
4. Click **"Grant Access"** or **"Edit"**
5. Add role: **"Storage Admin"** (roles/storage.admin)
6. Click **"Save"**

**Note:** This gives full storage access, which is fine for development.

### Option 2: Grant "Storage Legacy Bucket Reader" Role (List Only)

If you only need to list buckets but not full admin access:

1. Go to: https://console.cloud.google.com/iam-admin/serviceaccounts?project=diet-plan-app-483103
2. Click on: `vector-search-sa`
3. Click **"Permissions"** tab
4. Click **"Grant Access"**
5. Add role: **"Storage Legacy Bucket Reader"** (roles/storage.legacyBucketReader)
6. Click **"Save"**

### Option 3: Use Storage Object Admin (Current) - Works for Most Operations

If you already have "Storage Object Admin" role, you can:
- ✅ Create objects in buckets
- ✅ Read objects from buckets
- ✅ Delete objects
- ❌ List all buckets (but you can access specific buckets by name)

**For the diet plan app, this is usually sufficient** because you'll work with specific bucket names, not list all buckets.

## Verify Permissions

After granting permissions, wait 1-2 minutes for propagation, then test:

```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
python3 test_accounts_setup.py
```

## Current Status

- ✅ Vertex AI: Working
- ✅ Storage Object Admin: Working (can create/read objects)
- ⚠️  Storage Bucket List: Needs "Storage Admin" or "Storage Legacy Bucket Reader"

## Recommendation

For development: Grant **"Storage Admin"** role for simplicity.

For production: Use **"Storage Object Admin"** + **"Storage Legacy Bucket Reader"** for least privilege.

