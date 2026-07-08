#!/usr/bin/env python3
"""
Test script to verify Vertex AI setup for Anthropic Claude

Run this to verify your Vertex AI configuration is working correctly.
"""

import os
from dotenv import load_dotenv
from anthropic_client import get_client_info, get_anthropic_client

def test_configuration():
    """Test the Anthropic client configuration"""
    print("=" * 60)
    print("Testing Anthropic Vertex AI Configuration")
    print("=" * 60)
    print()

    # Load environment
    load_dotenv(override=True)

    # Show configuration
    print("Configuration Details:")
    print("-" * 60)
    get_client_info()
    print()

    # Check required environment variables
    print("Environment Variables:")
    print("-" * 60)
    use_vertex = os.getenv('CLAUDE_CODE_USE_VERTEX', '0')
    project_id = os.getenv('ANTHROPIC_VERTEX_PROJECT_ID')
    region = os.getenv('CLOUD_ML_REGION', 'NOT SET')

    print(f"CLAUDE_CODE_USE_VERTEX: {use_vertex}")
    print(f"ANTHROPIC_VERTEX_PROJECT_ID: {'Set' if project_id else 'NOT SET'}")
    print(f"CLOUD_ML_REGION: {region}")
    print()

    # Try to get client
    print("Client Initialization:")
    print("-" * 60)
    try:
        claude = get_anthropic_client()
        print("✓ Client created successfully")
        print(f"  Client type: {type(claude).__name__}")
        print()

        # Test a simple API call (optional - uncomment if you want to test actual API)
        # print("Testing API Call:")
        # print("-" * 60)
        # response = claude.messages.create(
        #     model="claude-sonnet-4-5",
        #     messages=[{"role": "user", "content": "Say 'Hello from Vertex AI!' if you're working"}],
        #     max_tokens=100
        # )
        # print(f"Response: {response.content[0].text}")
        # print("✓ API call successful")

    except Exception as e:
        print(f"✗ Error creating client: {e}")
        print()
        return False

    print("=" * 60)
    print("Configuration test complete!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    test_configuration()
