from core.api import create
from core.assertions import assert_true


async def test_setup_vendor(clients, store):
    """
    Creates a base vendor (lease type) for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    vendor_id = await create(clients.client, '/vendors', {
        "vendorName":          "Ontario Fleet Leasing Ltd.",
        "contactPerson":       "Sarah Mitchell",
        "type":                "lease",
        "address":             "789 Queensway Ave",
        "city":                "Toronto",
        "stateId":             2,
        "countryId":           1,
        "zipcode":             "M8Z 1N8",
        "phone":               "+1 416-555-0347",
        "mobile":              "+1 647-555-0198",
        "businessPhoneNumber": "+1 416-555-0300",
        "email":               "fleet@ontarioleasing.ca",
        "fax":                 None,
        "note":                "",
    })

    store.save("vendor_1", vendor_id)

    assert_true(isinstance(vendor_id, int), "Response should be a vendor ID (integer)")
    assert_true(vendor_id > 0,             "Vendor ID should be a positive integer")
