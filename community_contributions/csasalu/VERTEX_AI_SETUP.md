# Vertex AI Setup for Anthropic Claude

This document explains how the course has been configured to use Anthropic Claude via Google Cloud Vertex AI instead of the direct Anthropic API.

## What Was Changed

### 1. Environment Variables (.env file)

The `.env` file now includes Vertex AI configuration:

```bash
# Anthropic Vertex AI Configuration
CLAUDE_CODE_USE_VERTEX=${CLAUDE_CODE_USE_VERTEX}
CLOUD_ML_REGION=${CLOUD_ML_REGION}
ANTHROPIC_VERTEX_PROJECT_ID=${ANTHROPIC_VERTEX_PROJECT_ID}
```

Set these in your actual environment (not in the .env file):
```bash
export CLAUDE_CODE_USE_VERTEX=1
export CLOUD_ML_REGION=global
export ANTHROPIC_VERTEX_PROJECT_ID=your-gcp-project-id
```

### 2. Helper Utility (anthropic_client.py)

A new helper file `anthropic_client.py` has been created at the project root. This file:

- Automatically detects if Vertex AI is configured (via `CLAUDE_CODE_USE_VERTEX=1`)
- Uses `AnthropicVertex` when Vertex AI is configured
- Falls back to direct `Anthropic` API when not configured
- Provides a consistent interface for all notebooks

### 3. Updated Notebooks

The main course notebook has been updated:

**File:** `1_foundations/2_lab2.ipynb`

**Changes:**
- Import changed from `from anthropic import Anthropic` to `from anthropic_client import get_anthropic_client`
- Client initialization changed from `claude = Anthropic()` to `claude = get_anthropic_client()`

## How to Use

### For Main Course Files

The main course file (`1_foundations/2_lab2.ipynb`) has already been updated and will automatically use Vertex AI when your environment is configured.

### For Community Contribution Files

There are 64+ community contribution files that still use the direct Anthropic API. To update any of these:

1. Change the import:
   ```python
   # Old:
   from anthropic import Anthropic
   
   # New:
   from anthropic_client import get_anthropic_client
   ```

2. Change the client initialization:
   ```python
   # Old:
   claude = Anthropic()
   
   # New:
   claude = get_anthropic_client()
   ```

### Testing Your Setup

Run this in a notebook to verify your configuration:

```python
from anthropic_client import get_client_info
get_client_info()
```

You should see:
```
Configuration: Anthropic via Vertex AI
  Project ID: your-project-id
  Region: global
```

## Files Modified

1. `.env` - Added Vertex AI environment variable placeholders
2. `anthropic_client.py` - New helper utility (created)
3. `1_foundations/2_lab2.ipynb` - Updated to use helper utility
4. `VERTEX_AI_SETUP.md` - This documentation (created)

## Billing

When using Vertex AI:
- Claude API calls are billed through your Google Cloud Platform account
- Usage appears under Vertex AI in GCP billing
- Make sure your GCP project has Vertex AI API enabled
- Ensure you have proper IAM permissions for Vertex AI

## Switching Back to Direct API

To switch back to direct Anthropic API:

1. Set environment variable:
   ```bash
   export CLAUDE_CODE_USE_VERTEX=0
   ```

2. Make sure `ANTHROPIC_API_KEY` is set in your `.env` file

The helper utility will automatically detect the change and use the direct API.

## Community Contributions

Community contribution files have NOT been automatically updated to preserve the original submissions. If you want to use Vertex AI with community contributions, you'll need to manually update them following the pattern above.

## Questions?

If you encounter issues:
1. Run `get_client_info()` to verify your configuration
2. Check that your GCP credentials are properly set up
3. Verify your GCP project has Vertex AI API enabled
4. Ensure you have the required IAM permissions
