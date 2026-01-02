# Grant Storage Permissions to Service Account

## Quick Steps

Your service account needs the "Storage Object Admin" role to access Cloud Storage.

**Service Account Email:** `vector-search-sa@diet-plan-app-483103.iam.gserviceaccount.com`  
**Project ID:** `diet-plan-app-483103`

## Method 1: Google Cloud Console (Recommended)

1. **Open Service Accounts Page**
   - Go to: https://console.cloud.google.com/iam-admin/serviceaccounts?project=diet-plan-app-483103
   - Or navigate: IAM & Admin → Service Accounts

2. **Select Your Service Account**
   - Click on: `vector-search-sa`

3. **Grant Permissions**
   - Click the **"Permissions"** tab at the top
   - Click **"Grant Access"** button (or "Edit" if roles already exist)

4. **Add Storage Role**
   - In the "New principals" field, the service account should already be listed
   - In the "Select a role" dropdown, search for: `Storage Object Admin`
   - Select: **"Storage Object Admin"** (roles/storage.objectAdmin)
   - Click **"Save"**

5. **Verify**
   - You should see "Storage Object Admin" in the permissions list
   - Wait 1-2 minutes for permissions to propagate

## Method 2: Using gcloud CLI (If Installed)

If you have gcloud CLI installed, run:

```bash
gcloud projects add-iam-policy-binding diet-plan-app-483103 \
  --member="serviceAccount:vector-search-sa@diet-plan-app-483103.iam.gserviceaccount.com" \
  --role="roles/storage.objectAdmin"
```

## Verify Permissions

After granting permissions, test with:

```bash
cd /Users/prudhvichintala/Desktop/diet-plan-app
python3 test_accounts_setup.py
```

Or run the Cloud Storage test:

```python
from google.cloud import storage
import os

# Load from .env
with open('.env', 'r') as f:
    for line in f:
        if '=' in line and not line.startswith('#'):
            key, value = line.split('=', 1)
            os.environ[key] = value

client = storage.Client(project=os.getenv("GOOGLE_CLOUD_PROJECT"))
buckets = list(client.list_buckets())
print(f"✅ Success! Found {len(buckets)} bucket(s)")
```

## Alternative Roles

If you need more permissions, you can use:
- **Storage Admin** (roles/storage.admin) - Full control
- **Storage Object Admin** (roles/storage.objectAdmin) - Recommended for this app
- **Storage Object Creator** (roles/storage.objectCreator) - Can create but not list

For the diet plan app, **Storage Object Admin** is sufficient.

