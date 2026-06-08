from core.api import create
from core.assertions import assert_true


async def test_setup_vehicle_rate_plan(clients, store):
    """
    Creates a base vehicle rate plan for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    vehicle_type_id = store.get("vehicle_type_1")
    rate_name_id    = store.get("rate_name_1")

    rate_plan_id = await create(clients.rate, '/vehicleRatePlans', {
        "assetSpecTypeId":        vehicle_type_id,
        "assetRateNameId":        rate_name_id,
        "daily":                  25,
        "hourly":                 None,
        "weekly":                 None,
        "monthly":                None,
        "dailyMileageAllowance":  100,
        "weeklyMileageAllowance": 700,
        "monthlyMileageAllowance": 3000,
        "excessMileageCharge":    0.5,
        "excessDaily":            None,
        "excessHourly":           None,
        "fuelCharge":             None,
        "locationId":             None,
    })

    store.save("rate_plan_1", rate_plan_id)

    assert_true(isinstance(rate_plan_id, int), "Response should be a rate plan ID (integer)")
    assert_true(rate_plan_id > 0,              "Rate plan ID should be a positive integer")
