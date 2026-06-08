from core.api import create_form
from core.assertions import assert_true
from core.config import get_settings


async def test_setup_vehicle_type(clients, store):
    """
    Creates a base vehicle type for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    cfg = get_settings()

    vehicle_type_id = await create_form(clients.vehicle_catalog, '/VehicleTypes', {
        "name":     "Hatchback",
        "seats":    5,
        "baggages": 2,
        "clientId": cfg.client_id,
        "isActive": True,
    })

    store.save("vehicle_type_1", vehicle_type_id)

    assert_true(isinstance(vehicle_type_id, int), "Response should be a vehicle type ID (integer)")
    assert_true(vehicle_type_id > 0,              "Vehicle type ID should be a positive integer")
