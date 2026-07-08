# Community Contributions — Chetak Marulas

## About Me

- **Name:** Chetak Sasalu Marulasiddappa
- **GitHub:** [@csasalu](https://github.com/csasalu)
- **Email:** chetak.sasalu@gmail.com

## Course

**AI Engineer Agentic Track: The Complete Agent & MCP Course** by Ed Donner  
[Course Link](https://www.udemy.com/course/ai-engineer-agentic-track/) | [Repo](https://github.com/ed-donner/agents)

## Contributions

### Week 1 — Foundations

#### Lab 1: Claude via Vertex AI Integration
- Created alternative version of Lab 1 using **Anthropic Claude via Google Cloud Vertex AI**
- Built reusable helper utility (`anthropic_client.py`) for automatic client detection
- Supports both Vertex AI and direct Anthropic API with seamless switching
- Files:
  - `1_foundations/1_lab1_claude.py` - Lab 1 implementation with Claude
  - `anthropic_client.py` - Universal client helper utility
  - `test_vertex_setup.py` - Setup verification script
  - `VERTEX_AI_SETUP.md` - Complete setup documentation

#### Lab 2: Updated for Vertex AI Support
- Modified existing Lab 2 notebook to work with both APIs
- Demonstrates same agentic patterns with Claude models
- Uses helper utility for automatic API detection

#### Utility Scripts
- `update_community_notebooks.py` - Script to batch update community notebooks to support Vertex AI

## Key Features

### Anthropic Client Helper (`anthropic_client.py`)
- **Auto-detection:** Automatically detects Vertex AI configuration
- **Fallback:** Falls back to direct Anthropic API when Vertex AI not configured
- **Consistent Interface:** Works seamlessly with all course notebooks
- **Configuration Display:** `get_client_info()` function shows current setup

### Vertex AI Configuration
```bash
export CLAUDE_CODE_USE_VERTEX=1
export CLOUD_ML_REGION=global
export ANTHROPIC_VERTEX_PROJECT_ID=your-gcp-project-id
```

### Usage Pattern
```python
from anthropic_client import get_anthropic_client

# Automatically uses Vertex AI or direct API
claude = get_anthropic_client()

# Use normally
response = claude.messages.create(
    model="claude-sonnet-4-5",
    messages=[{"role": "user", "content": "Hello!"}],
    max_tokens=1024
)
```

## Setup Notes

### Prerequisites
- Google Cloud Platform account with Vertex AI enabled
- Anthropic models enabled in Vertex AI (requires application approval)
- Proper IAM permissions for Vertex AI

### Installation
```bash
cd agents
uv venv .venv --python 3.12
source .venv/bin/activate
uv pip install python-dotenv anthropic[vertex]
```

### Testing
```bash
python test_vertex_setup.py
```

## Benefits of This Approach

1. **Flexibility:** Switch between Vertex AI and direct API without code changes
2. **Backward Compatible:** All existing notebooks work without modification
3. **Cost Options:** Choose between GCP billing or direct Anthropic billing
4. **Enterprise Ready:** Vertex AI integration for corporate GCP accounts

## Contact

- GitHub: [@csasalu](https://github.com/csasalu)
- Email: chetak.sasalu@gmail.com
