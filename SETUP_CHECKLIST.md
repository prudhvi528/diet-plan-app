# Account Setup Checklist

Use this checklist to track your progress through the account setup process.

## OpenAI Setup

- [ ] Created OpenAI account at https://platform.openai.com
- [ ] Verified email address
- [ ] Added payment method
- [ ] Generated API key
- [ ] Saved API key securely (starts with `sk-`)
- [ ] Tested API key with test script
- [ ] Set usage limits (optional but recommended)

**API Key Location**: https://platform.openai.com/api-keys

---

## Google Cloud Setup

- [ ] Created Google Cloud account at https://cloud.google.com
- [ ] Completed account verification
- [ ] Added billing information
- [ ] Created project: `diet-plan-app`
- [ ] Enabled Vertex AI API
- [ ] Enabled Cloud Storage API
- [ ] Created service account: `vector-search-sa`
- [ ] Granted "Vertex AI User" role
- [ ] Granted "Storage Object Admin" role
- [ ] Downloaded service account key (JSON file)
- [ ] Saved key file securely (e.g., `backend/key.json`)
- [ ] Installed Google Cloud SDK
- [ ] Initialized gcloud: `gcloud init`
- [ ] Authenticated service account
- [ ] Created GCS bucket: `diet-plan-embeddings`
- [ ] Set environment variables

**Project Console**: https://console.cloud.google.com

---

## Environment Variables

Set these in your shell or `.env` file:

- [ ] `OPENAI_API_KEY=sk-...`
- [ ] `GOOGLE_CLOUD_PROJECT=diet-plan-app`
- [ ] `GOOGLE_APPLICATION_CREDENTIALS=./key.json`
- [ ] `REGION=us-central1`

**Test with**: `python test_accounts_setup.py`

---

## Verification

- [ ] Ran test script: `python test_accounts_setup.py`
- [ ] OpenAI API test passed
- [ ] Google Cloud Vertex AI test passed
- [ ] All environment variables verified

---

## Security Checklist

- [ ] API keys stored securely
- [ ] Service account key file saved
- [ ] `.env` file created (not committed to Git)
- [ ] `.gitignore` includes `.env` and `key.json`
- [ ] No credentials in code or documentation

---

## Quick Commands Reference

### Set Environment Variables (macOS/Linux)
```bash
export OPENAI_API_KEY="sk-your-key-here"
export GOOGLE_CLOUD_PROJECT="diet-plan-app"
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/diet-plan-app/backend/key.json"
export REGION="us-central1"
```

### Test Setup
```bash
# Install dependencies
pip install openai google-cloud-aiplatform google-cloud-storage

# Run test
python test_accounts_setup.py
```

### Verify Google Cloud
```bash
gcloud config get-value project
gcloud auth list
gcloud ai operations list --region=us-central1
```

### Verify OpenAI
```bash
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

---

## Next Steps After Setup

Once all checkboxes are complete:

1. ✅ **Verify everything works** - Run `test_accounts_setup.py`
2. **Initialize project structure** - See ACTION_PLAN.md
3. **Set up database** - PostgreSQL installation
4. **Create basic RAG pipeline** - See OPENAI_VERTEXAI_SETUP.md

---

## Troubleshooting

### OpenAI Issues
- **API key not working**: Regenerate at https://platform.openai.com/api-keys
- **Rate limits**: Check usage at https://platform.openai.com/usage
- **Billing issues**: Check at https://platform.openai.com/account/billing

### Google Cloud Issues
- **Permission denied**: Verify service account roles
- **API not enabled**: Enable in API Library
- **Project not found**: Run `gcloud config set project diet-plan-app`

---

## Cost Monitoring

### OpenAI
- Monitor: https://platform.openai.com/usage
- Set limits: https://platform.openai.com/account/limits

### Google Cloud
- Monitor: https://console.cloud.google.com/billing
- Free trial: $300 credit for 90 days

---

**Status**: ⬜ Not Started | 🟡 In Progress | ✅ Complete

