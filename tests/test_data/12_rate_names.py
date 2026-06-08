from core.api import create
from core.assertions import assert_true


async def test_setup_rate_name(clients, store):
    """
    Creates a base rate name for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    rate_name_id = await create(clients.rate, '/assetRateNames', {
        "name":               "AssertFlow Rate 1",
        "description":        "Base rate used for AssertFlow automated test runs",
        "vehicleUsageTypeId": 1,
        "priority":           0,
        "isSeasonal":         False,
        "locationId":         None,
        "startDate":          None,
        "endDate":            None,
    })

    store.save("rate_name_1", rate_name_id)

    assert_true(isinstance(rate_name_id, int), "Response should be a rate name ID (integer)")
    assert_true(rate_name_id > 0,              "Rate name ID should be a positive integer")
