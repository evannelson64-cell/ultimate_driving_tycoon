"""Vehicle model implementation."""

from dataclasses import dataclass


@dataclass
class Vehicle:
    """A vehicle object. Hidden from LLMs; only the schema in /spec/ is visible."""
    
    id: str
    name: str
    speed: float  # mph
    owner_id: str
    
    def to_dict(self) -> dict:
        """Serialize to the contract defined in spec/vehicles.json"""
        return {
            "id": self.id,
            "name": self.name,
            "speed": self.speed,
            "owner_id": self.owner_id,
        }
