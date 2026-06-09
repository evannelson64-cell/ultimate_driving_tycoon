# Architecture: Schema-First Modular Design for LLMs

## Problem

Free-tier LLMs have small context windows (2K–8K tokens). If you send them the entire codebase to understand an operation, you waste tokens and hit limits fast.

## Solution: Contracts Instead of Code

**Contracts** are JSON/YAML specs that describe *what* your functions/objects do **without revealing *how* they work**.

### Directory Structure

```
.
├── spec/                    # LLM-readable contracts (send these to models)
│   ├── vehicles.json       # Vehicle object schema
│   ├── operations.json     # List of available functions & signatures
│   └── README.md           # How to use the spec
├── src/                    # Implementation (hidden from LLMs)
│   ├── models/
│   │   └── vehicle.py
│   ├── services/
│   │   └── operations.py
│   └── __init__.py
├── tests/                  # Tests (validate both spec & impl)
│   └── test_operations.py
├── README.md
├── ARCHITECTURE.md         # This file
└── pyproject.toml
```

### Example: Vehicle Object

**What the LLM sees** (`spec/vehicles.json`):
```json
{
  "Vehicle": {
    "type": "object",
    "properties": {
      "id": {"type": "string", "description": "Unique vehicle ID"},
      "name": {"type": "string", "description": "Vehicle name"},
      "speed": {"type": "number", "description": "Current speed (mph)"}
    },
    "required": ["id", "name", "speed"]
  }
}
```

**What stays hidden** (`src/models/vehicle.py`):
```python
class Vehicle:
    def __init__(self, id: str, name: str, speed: float):
        self._id = id
        self._name = name
        self._speed = speed
        # ... complex internal state ...
    
    def accelerate(self, delta: float) -> None:
        # Thousands of lines of physics simulation
        pass
```

### Example: Function Signature

**What the LLM sees** (`spec/operations.json`):
```json
{
  "accelerate": {
    "description": "Increase vehicle speed",
    "parameters": {
      "vehicle_id": {"type": "string"},
      "delta": {"type": "number", "description": "Speed increase (mph)"}
    },
    "returns": {
      "type": "object",
      "properties": {
        "success": {"type": "boolean"},
        "new_speed": {"type": "number"}
      }
    }
  }
}
```

**The implementation** (`src/services/operations.py`):
```python
def accelerate(vehicle_id: str, delta: float) -> dict:
    # Implementation hidden; LLM only knows the signature above
    vehicle = get_vehicle(vehicle_id)
    vehicle.accelerate(delta)
    return {"success": True, "new_speed": vehicle.speed}
```

## Workflow

1. **Define the contract** in `spec/` (JSON/YAML)
2. **Implement locally** in `src/` (full code)
3. **Export to LLM** — send only `spec/` files
4. **LLM operates** — calls functions by name + args, based on spec
5. **Validate** — tests confirm spec matches implementation

## Benefits

- **Small context** — LLM sees ~500 tokens of spec, not 50K tokens of code
- **Modular growth** — add new features without bloating LLM context
- **Type safety** — JSON schemas enforce contracts
- **Flexibility** — swap implementations without re-briefing LLM
- **Scalability** — works for projects with 10+ modules

## Next Steps

1. Define your first object in `spec/`
2. Implement in `src/`
3. Add a function spec in `spec/operations.json`
4. Write tests to validate both
5. Generate a manifest file for LLMs to import your contracts
