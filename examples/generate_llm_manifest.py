"""
Example: Export spec manifest for LLM consumption.

This script shows how to package your contracts (spec/) into a format
that an LLM can import and use to call your functions without seeing code.
"""

import json
from pathlib import Path


def generate_llm_manifest():
    """Combine spec files into a single manifest for LLM import."""
    spec_dir = Path(__file__).parent.parent / "spec"
    
    manifest = {
        "project": "ultimate-driving-tycoon",
        "version": "0.1.0",
        "description": "Modular AI project with schema-first design",
        "contracts": {},
    }
    
    # Load vehicles schema
    with open(spec_dir / "vehicles.json") as f:
        manifest["contracts"]["objects"] = json.load(f)
    
    # Load operations
    with open(spec_dir / "operations.json") as f:
        manifest["contracts"]["operations"] = json.load(f)
    
    return manifest


def print_for_llm():
    """Print the manifest in a format ready to paste into an LLM prompt."""
    manifest = generate_llm_manifest()
    
    prompt = f"""
# System Context for Tycoon AI Assistant

You are an AI assistant for the {manifest['description']}.

## Available Objects

```json
{json.dumps(manifest['contracts']['objects'], indent=2)}
```

## Available Operations

```json
{json.dumps(manifest['contracts']['operations'], indent=2)}
```

## Instructions

1. The user will ask you to perform actions on vehicles or other objects.
2. You can only call the operations defined above.
3. Each operation has:
   - `description`: What it does
   - `parameters`: What inputs it needs (names and types)
   - `returns`: What you'll get back
4. Respond with function calls in this format:
   ```
   CALL: operation_name(param1="value", param2=123)
   ```
5. Never try to access implementation details. Trust the contracts.
6. If something can't be done with the available operations, say so.

Ready to assist!
"""
    
    print(prompt)


if __name__ == "__main__":
    # Example: Generate and display the manifest
    manifest = generate_llm_manifest()
    print("=== LLM Manifest (what to send to models) ===\n")
    print(json.dumps(manifest, indent=2))
    print("\n\n=== Ready-to-paste LLM System Prompt ===\n")
    print_for_llm()
