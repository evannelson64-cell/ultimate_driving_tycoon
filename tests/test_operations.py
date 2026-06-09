"""Tests validate both spec and implementation."""

import pytest
from src.models.vehicle import Vehicle
from src.services.operations import add_vehicle, accelerate, get_vehicle


def test_vehicle_matches_spec():
    """Verify Vehicle object matches spec/vehicles.json schema."""
    v = Vehicle(id="v1", name="Tesla", speed=60.0, owner_id="player1")
    d = v.to_dict()
    
    # Check required fields from spec
    assert "id" in d
    assert "name" in d
    assert "speed" in d
    assert "owner_id" in d
    assert isinstance(d["id"], str)
    assert isinstance(d["name"], str)
    assert isinstance(d["speed"], (int, float))
    assert isinstance(d["owner_id"], str)


def test_accelerate_operation():
    """Test accelerate function. Signature in spec/operations.json"""
    v = Vehicle(id="v1", name="Tesla", speed=50.0, owner_id="player1")
    add_vehicle(v)
    
    result = accelerate("v1", 10.0)
    
    assert result["success"] is True
    assert result["new_speed"] == 60.0


def test_accelerate_nonexistent_vehicle():
    """Test accelerate handles missing vehicles gracefully."""
    result = accelerate("nonexistent", 10.0)
    
    assert result["success"] is False
    assert "Vehicle not found" in result["message"]


def test_get_vehicle_operation():
    """Test get_vehicle function. Signature in spec/operations.json"""
    v = Vehicle(id="v2", name="BMW", speed=45.0, owner_id="player2")
    add_vehicle(v)
    
    result = get_vehicle("v2")
    
    assert result["found"] is True
    assert result["vehicle"]["name"] == "BMW"
    assert result["vehicle"]["speed"] == 45.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
