# `/spec` — LLM-Ready Contracts

This folder contains JSON schemas and function signatures for all objects and operations in this project.

**Send this folder to your LLM.** They don't need the implementation; these contracts tell them exactly what they can do.

## Files

- **`vehicles.json`** — Schema for Vehicle objects. Shows what fields a Vehicle has.
- **`operations.json`** — Available functions: `accelerate()`, `brake()`, `get_vehicle()`. Defines inputs and outputs.

## How to Use with an LLM

### 1. Send the Spec

Include these files in your LLM prompt:

```
You are an AI assistant for a modular vehicle management system.
Here are the contracts for objects and operations you can use:

Objects:
[contents of vehicles.json]

Operations:
[contents of operations.json]

Your task: [describe what you want the LLM to do]
```

### 2. LLM Generates Function Calls

Instead of reading implementation code, the LLM sees only:

```json
{
  "accelerate": {
    "description": "Increase a vehicle's speed",
    "parameters": { "vehicle_id": "string", "delta": "number" },
    "returns": { "success": "boolean", "new_speed": "number" }
  }
}
```

It can now say: "I should call `accelerate` with vehicle_id='v1' and delta=10"

### 3. Your Application Executes

Your code (in `/src/`) interprets the LLM's function call and executes it locally. The LLM never sees the actual implementation.

## Benefits

- **Small context window** — Spec is ~1KB vs 50KB+ for full code
- **No code leaks** — Proprietary logic stays hidden
- **Type-safe contracts** — JSON schema validates inputs/outputs
- **Easy to evolve** — Update implementation without briefing LLM again

## Adding New Operations

1. Add a new entry to `operations.json`
2. Implement in `src/services/`
3. Update tests in `tests/`
4. Spec is automatically up-to-date for LLM use

---

**Never modify this folder to hide important information from the LLM.**  
The spec should accurately reflect what operations are available and what they expect.
