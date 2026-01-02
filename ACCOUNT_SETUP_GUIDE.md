# Account Setup Guide - Step by Step

This guide will walk you through setting up both OpenAI and Google Cloud accounts for the diet planning application.

## Estimated Time: 30-45 minutes

---

## Part 1: OpenAI Account Setup (15 minutes)

### Step 1: Create OpenAI Account

1. **Visit OpenAI Platform**
   - Go to: https://platform.openai.com
   - Click "Sign up" or "Log in" if you already have an account

2. **Sign Up Process**
   - Enter your email address
   - Create a password
   - Verify your email address
   - Complete any additional verification steps

3. **Add Payment Method**
   - Go to: https://platform.openai.com/account/billing
   - Click "Add payment method"
   - Add a credit/debit card
   - **Note**: OpenAI uses pay-as-you-go billing. You'll only be charged for what you use.

### Step 2: Generate API Key

1. **Navigate to API Keys**
   - Go to: https://platform.openai.com/api-keys
   - Click "Create new secret key"

2. **Create and Save Key**
   - Give it a name: "Diet Plan App"
   - Click "Create secret key"
   - **IMPORTANT**: Copy the key immediately (starts with `sk-`)
   - Store it securely - you won't be able to see it again!

3. **Save Your Key**
   ```bash
   # Create a secure file to store your key temporarily
   echo YOUR_API_KEY_HERE > ~/.diet-plan-env
   chmod 600 ~/.diet-plan-env
   ```

### Step 3: Test Your API Key

**Option A: Using curl (Terminal)**
```bash
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_API_KEY_HERE"
```

**Option B: Using Python**
```python
from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY_HERE")

# Test embedding
response = client.embeddings.create(
    model="text-embedding-ada-002",
    input="Test diet plan query"
)
print("OpenAI API is working!")
print(f"Embedding dimension: {len(response.data[0].embedding)}")
```

**Option C: Using Node.js**
```javascript
const OpenAI = require('openai');

const openai = new OpenAI({
  apiKey: 'YOUR_API_KEY_HERE'
});

// Test embedding
async function test() {
  const response = await openai.embeddings.create({
    model: 'text-embedding-ada-002',
    input: 'Test diet plan query'
  });
  console.log('OpenAI API is working!');
  console.log(`Embedding dimension: ${response.data[0].embedding.length}`);
}

test();
```

### Step 4: Set Usage Limits (Optional but Recommended)

1. **Set Soft Limits**
   - Go to: https://platform.openai.com/account/limits
   - Set monthly spending limit (e.g., $50/month)
   - This prevents unexpected charges

2. **Monitor Usage**
   - Go to: https://platform.openai.com/usage
   - Check your usage regularly

### ✅ OpenAI Setup Complete!

**What you should have:**
- ✅ OpenAI account created
- ✅ Payment method added
- ✅ API key generated and saved
- ✅ API key tested and working

---

## Part 2: Google Cloud Account Setup (20-30 minutes)

### Step 1: Create Google Cloud Account

1. **Visit Google Cloud**
   - Go to: https://cloud.google.com
   - Click "Get started for free" or "Sign in"

2. **Sign Up Process**
   - Use your Google account (or create one)
   - Accept terms and conditions
   - **Free Trial**: Google offers $300 free credit for 90 days!

3. **Complete Account Setup**
   - Enter billing information (required even for free trial)
   - Verify your phone number
   - Complete account verification

### Step 2: Create a New Project

1. **Navigate to Projects**
   - Go to: https://console.cloud.google.com
   - Click the project dropdown at the top
   - Click "New Project"

2. **Project Details**
   - **Project name**: `diet-plan-app` (or your preferred name)
   - **Project ID**: Will be auto-generated (e.g., `diet-plan-app-123456`)
   - **Organization**: Leave as default (if applicable)
   - Click "Create"

3. **Select Your Project**
   - Wait for project creation (30-60 seconds)
   - Select your new project from the dropdown

### Step 3: Enable Required APIs

1. **Enable Vertex AI API**
   - Go to: https://console.cloud.google.com/apis/library/aiplatform.googleapis.com
   - Or search for "Vertex AI API" in the API Library
   - Click "Enable"
   - Wait for activation (1-2 minutes)

2. **Enable Cloud Storage API** (needed for embeddings)
   - Go to: https://console.cloud.google.com/apis/library/storage-component.googleapis.com
   - Or search for "Cloud Storage API"
   - Click "Enable"

3. **Verify APIs are Enabled**
   - Go to: https://console.cloud.google.com/apis/dashboard
   - You should see both APIs listed

### Step 4: Create Service Account

1. **Navigate to Service Accounts**
   - Go to: https://console.cloud.google.com/iam-admin/serviceaccounts
   - Click "Create Service Account"

2. **Service Account Details**
   - **Name**: `vector-search-sa`
   - **Description**: "Service account for Vertex AI Vector Search"
   - Click "Create and Continue"

3. **Grant Permissions**
   - **Role**: Select "Vertex AI User"
   - Click "Add Another Role"
   - **Role**: Select "Storage Object Admin" (for GCS access)
   - Click "Continue"

4. **Grant Access (Optional)**
   - Skip this step for now
   - Click "Done"

### Step 5: Create and Download Service Account Key

1. **Create Key**
   - Click on your service account: `vector-search-sa`
   - Go to "Keys" tab
   - Click "Add Key" → "Create new key"
   - Select "JSON" format
   - Click "Create"

2. **Save the Key File**
   - The JSON file will download automatically
   - **IMPORTANT**: Save this file securely!
   - Recommended location: `~/diet-plan-app/backend/key.json`
   - **Never commit this file to Git!**

3. **Set Environment Variable**
   ```bash
   # Add to your shell profile (~/.zshrc or ~/.bashrc)
   export GOOGLE_APPLICATION_CREDENTIALS="$HOME/diet-plan-app/backend/key.json"
   export GOOGLE_CLOUD_PROJECT="diet-plan-app"  # Your project ID
   export REGION="us-central1"  # Or your preferred region
   
   # Reload your shell
   source ~/.zshrc  # or source ~/.bashrc
   ```

### Step 6: Install Google Cloud SDK (if not already installed)

**Check if installed:**
```bash
gcloud --version
```

**If not installed:**

**macOS:**
```bash
# Using Homebrew
brew install --cask google-cloud-sdk

# Or download from:
# https://cloud.google.com/sdk/docs/install
```

**Linux:**
```bash
# Download and install
curl https://sdk.cloud.google.com | bash
exec -l $SHELL
```

**Windows:**
- Download from: https://cloud.google.com/sdk/docs/install
- Run the installer

**Initialize:**
```bash
gcloud init
# Follow the prompts:
# - Select your account
# - Select your project: diet-plan-app
# - Choose default region: us-central1
```

### Step 7: Authenticate with Service Account

```bash
# Set the project
gcloud config set project diet-plan-app

# Authenticate using service account
gcloud auth activate-service-account \
  --key-file=$GOOGLE_APPLICATION_CREDENTIALS

# Verify authentication
gcloud auth list
```

### Step 8: Test Google Cloud Setup

**Test with Python:**
```python
from google.cloud import aiplatform

# Initialize Vertex AI
aiplatform.init(
    project="diet-plan-app",  # Your project ID
    location="us-central1"
)

print("Google Cloud Vertex AI initialized successfully!")
```

**Test with gcloud CLI:**
```bash
# List Vertex AI operations
gcloud ai operations list --region=us-central1

# This should work without errors
```

### Step 9: Create GCS Bucket for Embeddings

```bash
# Create bucket for storing embeddings
gsutil mb -p diet-plan-app -c STANDARD -l us-central1 gs://diet-plan-embeddings

# Verify bucket created
gsutil ls
```

### ✅ Google Cloud Setup Complete!

**What you should have:**
- ✅ Google Cloud account created
- ✅ Project created: `diet-plan-app`
- ✅ Vertex AI API enabled
- ✅ Cloud Storage API enabled
- ✅ Service account created
- ✅ Service account key downloaded
- ✅ Google Cloud SDK installed and configured
- ✅ GCS bucket created

---

## Part 3: Verify Everything Works (5 minutes)

### Create a Test Script

**Python Test (`test_setup.py`):**
```python
import os
from openai import OpenAI
from google.cloud import aiplatform

# Test OpenAI
print("Testing OpenAI...")
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = openai_client.embeddings.create(
    model="text-embedding-ada-002",
    input="Test query"
)
print(f"✅ OpenAI working! Embedding dimension: {len(response.data[0].embedding)}")

# Test Google Cloud
print("\nTesting Google Cloud Vertex AI...")
aiplatform.init(
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location=os.getenv("REGION", "us-central1")
)
print("✅ Google Cloud Vertex AI initialized!")

print("\n🎉 All accounts set up successfully!")
```

**Run the test:**
```bash
# Set environment variables
export OPENAI_API_KEY="sk-your-key-here"
export GOOGLE_CLOUD_PROJECT="diet-plan-app"
export GOOGLE_APPLICATION_CREDENTIALS="~/diet-plan-app/backend/key.json"
export REGION="us-central1"

# Run test
python test_setup.py
```

---

## Part 4: Save Your Credentials Securely

### Create Environment File Template

Create `.env.example` (template):
```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_EMBEDDING_MODEL=text-embedding-ada-002

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT=diet-plan-app
GOOGLE_APPLICATION_CREDENTIALS=./key.json
REGION=us-central1

# Vertex AI (will be set after index creation)
VERTEX_INDEX_ENDPOINT=
DEPLOYED_INDEX_ID=

# GCS Bucket
GCS_BUCKET_NAME=diet-plan-embeddings

# Database (to be set up later)
DATABASE_URL=postgresql://user:password@localhost:5432/dietplan
```

Create `.env` (actual - DO NOT COMMIT TO GIT):
```bash
# Copy the template
cp .env.example .env

# Edit with your actual values
nano .env  # or use your preferred editor
```

### Add to .gitignore

Create or update `.gitignore`:
```
# Environment variables
.env
.env.local

# Google Cloud credentials
key.json
*.json
!package.json

# Node modules
node_modules/

# Python
__pycache__/
*.pyc
venv/
.venv/
```

---

## Checklist

Before moving to the next step, verify:

### OpenAI
- [ ] Account created and verified
- [ ] Payment method added
- [ ] API key generated
- [ ] API key tested successfully
- [ ] Usage limits set (optional)

### Google Cloud
- [ ] Account created
- [ ] Project created: `diet-plan-app`
- [ ] Vertex AI API enabled
- [ ] Cloud Storage API enabled
- [ ] Service account created: `vector-search-sa`
- [ ] Service account key downloaded
- [ ] Google Cloud SDK installed
- [ ] Authentication configured
- [ ] GCS bucket created
- [ ] Environment variables set

### Security
- [ ] API keys saved securely
- [ ] `.env` file created (not committed to Git)
- [ ] `.gitignore` configured
- [ ] Service account key stored securely

---

## Troubleshooting

### OpenAI Issues

**Problem**: API key not working
- **Solution**: Regenerate key at https://platform.openai.com/api-keys

**Problem**: Rate limit errors
- **Solution**: Check usage limits at https://platform.openai.com/account/limits

### Google Cloud Issues

**Problem**: "Permission denied" errors
- **Solution**: 
  - Verify service account has correct roles
  - Check `GOOGLE_APPLICATION_CREDENTIALS` path
  - Re-authenticate: `gcloud auth activate-service-account --key-file=key.json`

**Problem**: API not enabled
- **Solution**: 
  - Go to API Library
  - Search for the API
  - Click "Enable"

**Problem**: Project not found
- **Solution**: 
  - Verify project ID: `gcloud config get-value project`
  - Set project: `gcloud config set project diet-plan-app`

---

## Next Steps

Once accounts are set up:

1. ✅ **Test both APIs** (use test script above)
2. **Initialize project structure** (see ACTION_PLAN.md)
3. **Set up database** (PostgreSQL)
4. **Create basic RAG pipeline** (see OPENAI_VERTEXAI_SETUP.md)

---

## Cost Estimates

### OpenAI (Pay-as-you-go)
- **GPT-4 Turbo**: ~$0.01 per 1K input tokens, ~$0.03 per 1K output tokens
- **Embeddings**: $0.0001 per 1K tokens
- **Estimated**: $0.10-0.50 per diet plan generation
- **Monthly estimate**: $20-100 for moderate usage

### Google Cloud
- **Free Trial**: $300 credit for 90 days
- **Vertex AI Vector Search**: 
  - Index storage: $0.10/GB/month
  - Queries: $0.10 per 1K queries
- **Cloud Storage**: $0.020/GB/month (first 5GB free)
- **Estimated**: $20-50/month after free trial

**Total estimated cost**: $40-150/month for moderate usage

---

## Support Resources

- **OpenAI Docs**: https://platform.openai.com/docs
- **Google Cloud Docs**: https://cloud.google.com/docs
- **Vertex AI Guide**: https://cloud.google.com/vertex-ai/docs
- **Setup Guide**: See OPENAI_VERTEXAI_SETUP.md

---

**🎉 Congratulations!** You've completed the account setup. You're now ready to start building!

