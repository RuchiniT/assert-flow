from core.api import create
from core.assertions import assert_true
from core.config import get_settings


async def test_setup_driver(clients, store):

    cfg = get_settings()

    driver_id = await create(clients.client, '/drivers', {
        "firstName":            "Ethan",
        "lastName":             "McAllister",
        "licenseNumber":        "D1234-56789-01234",
        "licenseExpiryDate":    "2027-11-15",
        "phone":                "+1 416-555-8392",
        "email":                "ethan.mcallister@gmail.com",
        "status":               "Available",
        "clientId":             cfg.client_id
    })

    store.save("driver_1", driver_id)

    assert_true(isinstance(driver_id, int), "Response should be a driver ID (integer)")
    assert_true(driver_id > 0,             "Driver ID should be a positive integer")

