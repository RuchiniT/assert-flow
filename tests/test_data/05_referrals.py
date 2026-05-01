from core.api import create
from core.assertions import assert_true


async def test_setup_referral(clients, store):
    """
    Creates a base referral (company) for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    referral_id = await create(clients.client, '/referrals', {
        "referralName":   "Maple Drive Auto Group",
        "contactName":    "Daniel Thompson",
        "address":        "250 Yonge Street",
        "city":           "Toronto",
        "stateId":        2,
        "countryId":      1,
        "zipcode":        "M5B 2L7",
        "phone":          "+1 416-555-0192",
        "email":          "referrals@mapledrive.ca",
        "website":        "https://www.mapledrive.ca",
        "calculationType": 2,
        "commissionRate": 10,
    })

    store.save("referral_1", referral_id)

    assert_true(isinstance(referral_id, int), "Response should be a referral ID (integer)")
    assert_true(referral_id > 0,             "Referral ID should be a positive integer")
