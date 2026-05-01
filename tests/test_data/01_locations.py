from core.api import create
from core.assertions import assert_true
from core.config import get_settings


async def test_setup_location(clients, store):
    """
    Creates base location data for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    cfg = get_settings()

    location_id = await create(clients.location, '/locations', {
        "name":        "Maple Leaf Car Rentals – Downtown Toronto",
        "contactName": "Daniel Thompson",
        "email":       "toronto@mapleleafrentals.ca",
        "phone":       "+1 416-555-7823",
        "altPhone":    "+1 647-555-1945",
        "street":      "125 Front Street West",
        "city":        "Toronto",
        "postalCode":  "M5J 2X6",
        "countryId":   "1",
        "stateId":     "2",
        "isActive":    True,
        "isDefault":   False,
        "clientId":    cfg.client_id,
    })

    store.save("location_1", location_id)

    assert_true(isinstance(location_id, int), "Response should be a location ID (integer)")
    assert_true(location_id > 0,             "Location ID should be a positive integer")
