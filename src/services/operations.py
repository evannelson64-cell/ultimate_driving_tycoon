"""Operations service. Implements functions defined in spec/operations.json"""

from src.models.vehicle import Vehicle

# Simple in-memory store for demo purposes
_vehicles = {}


def accelerate(vehicle_id: str, delta: float) -> dict:
    """Increase vehicle speed. Signature defined in spec/operations.json"""
    if vehicle_id not in _vehicles:
        return {"success": False, "message": "Vehicle not found"}
    
    vehicle = _vehicles[vehicle_id]
    vehicle.speed += delta
    return {
        "success": True,
        "new_speed": vehicle.speed,
        "message": f"Vehicle {vehicle_id} accelerated to {vehicle.speed} mph"
    }


def brake(vehicle_id: str, delta: float) -> dict:
    """Decrease vehicle speed. Signature defined in spec/operations.json"""
    if vehicle_id not in _vehicles:
        return {"success": False, "message": "Vehicle not found"}
    
    vehicle = _vehicles[vehicle_id]
    vehicle.speed = max(0, vehicle.speed - delta)  # Can't go below 0
    return {
        "success": True,
        "new_speed": vehicle.speed,
    }


def get_vehicle(vehicle_id: str) -> dict:
    """Retrieve vehicle state. Signature defined in spec/operations.json"""
    if vehicle_id not in _vehicles:
        return {"found": False, "vehicle": None}
    
    vehicle = _vehicles[vehicle_id]
    return {
        "found": True,
        "vehicle": vehicle.to_dict(),
    }


def add_vehicle(vehicle: Vehicle) -> None:
    """(Internal helper) Register a vehicle."""
    _vehicles[vehicle.id] = vehicle
