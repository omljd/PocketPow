#!/usr/bin/env python
"""Quick test to verify PocketPaw dependencies are installed."""
import sys

try:
    import anthropic
    print("✓ anthropic")
except ImportError as e:
    print(f"✗ anthropic: {e}")
    sys.exit(1)

try:
    import fastapi
    print("✓ fastapi")
except ImportError as e:
    print(f"✗ fastapi: {e}")
    sys.exit(1)

try:
    import uvicorn
    print("✓ uvicorn")
except ImportError as e:
    print(f"✗ uvicorn: {e}")
    sys.exit(1)

try:
    import pydantic
    print("✓ pydantic")
except ImportError as e:
    print(f"✗ pydantic: {e}")
    sys.exit(1)

print("\n✓ All core dependencies installed!")
