"""
Anthropic Client Helper for Vertex AI Integration

This module provides a unified way to initialize the Anthropic client,
automatically using Vertex AI when configured, or falling back to direct API.

Usage in notebooks:
    from anthropic_client import get_anthropic_client
    claude = get_anthropic_client()
"""

import os
from dotenv import load_dotenv

def get_anthropic_client():
    """
    Get an Anthropic client, using Vertex AI if configured, otherwise direct API.

    Returns:
        Anthropic or AnthropicVertex: Configured client instance
    """
    load_dotenv(override=True)

    use_vertex = os.getenv('CLAUDE_CODE_USE_VERTEX', '0') == '1'

    if use_vertex:
        # Use Vertex AI
        from anthropic import AnthropicVertex

        project_id = os.getenv('ANTHROPIC_VERTEX_PROJECT_ID')
        region = os.getenv('CLOUD_ML_REGION', 'global')

        if not project_id:
            raise ValueError(
                "ANTHROPIC_VERTEX_PROJECT_ID must be set when CLAUDE_CODE_USE_VERTEX=1"
            )

        print(f"Using Anthropic via Vertex AI (Region: {region})")
        return AnthropicVertex(project_id=project_id, region=region)
    else:
        # Use direct Anthropic API
        from anthropic import Anthropic

        api_key = os.getenv('ANTHROPIC_API_KEY')
        if api_key:
            print("Using direct Anthropic API")
        else:
            print("Warning: ANTHROPIC_API_KEY not set")

        return Anthropic()


def get_client_info():
    """
    Display information about the configured Anthropic client.
    Useful for debugging and verification.
    """
    load_dotenv(override=True)

    use_vertex = os.getenv('CLAUDE_CODE_USE_VERTEX', '0') == '1'

    if use_vertex:
        project_id = os.getenv('ANTHROPIC_VERTEX_PROJECT_ID')
        region = os.getenv('CLOUD_ML_REGION', 'global')
        print("Configuration: Anthropic via Vertex AI")
        print(f"  Project ID: {'Set' if project_id else 'NOT SET'}")
        print(f"  Region: {region}")
    else:
        api_key = os.getenv('ANTHROPIC_API_KEY')
        print("Configuration: Direct Anthropic API")
        if api_key:
            print("  API Key: Set")
        else:
            print("  API Key: NOT SET")
