from core.api import create
from core.assertions import assert_true


async def test_setup_insurance_provider(clients, store):
    """
    Creates base insurance provider data for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    provider_id = await create(clients.lookup, '/insurance/providers', {
        "name":         "Maple Shield Insurance",
        "contactName":  "Olivia Bennett",
        "email":        "contact@mapleshield.ca",
        "phone":        "+1 416-555-6721",
        "altPhone":     None,
        "street":       "250 King Street West",
        "city":         "Toronto",
        "stateId":       2,
        "postalCode":   "M5V 1H8",
        "countryId":    1
    })

    store.save("insurance_provider_1", provider_id)

    assert_true(isinstance(provider_id, int), "Response should be an insurance provider ID (integer)")
    assert_true(provider_id > 0,             "Insurance provider ID should be a positive integer")
