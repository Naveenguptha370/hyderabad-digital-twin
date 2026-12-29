"""Unit tests for electric bus fleet allocator."""

from app.services.bus_fleet import allocate_electric_buses


def test_bus_fleet_allocates_more_to_congested_zones():
    zones = [
        {"code": "HITEC", "name": "HITEC City", "traffic": {"congestion_index": 80.0}},
        {"code": "JUBI", "name": "Jubilee Hills", "traffic": {"congestion_index": 20.0}},
    ]
    res = allocate_electric_buses(zones, 100)
    assert res[0]["allocated_buses"] > res[1]["allocated_buses"]
