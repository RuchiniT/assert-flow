from core.api import create
from core.assertions import assert_true
from core.code import get_code


async def test_setup_customer(clients, store):
    """
    Creates a base customer for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    code = await get_code(clients.customer, '/customers/code', 'CUSTOMER')

    insurance_provider_id = store.get("insurance_provider_1")

    customer_id = await create(clients.customer, '/customers', {
        "code":            code,
        "firstName":       "Daniel",
        "lastName":        "Thompson",
        "email":           "daniel.thompson@assertflow.test",
        "phone":           "14165557823",
        "cPhone":          "16475551945",
        "bPhone":          "14165550192",
        "idNumber":        "ON-482910573",
        "passportNumber":  None,
        "dateOfBirth":     "1990-06-15",
        "companyName":     "Ontario Tech Solutions",
        "employerAddress": "789 Bay Street, Toronto, ON M5G 2C8",
        "employerPhone":   None,
        "isActive":        True,
        "isPrimary":       True,

        "address": {
            "addressType": "main",
            "street":      "125 Front Street West",
            "city":        "Toronto",
            "stateId":     2,
            "countryId":   1,
            "postalCode":  "M5J 2X6",
            "isPrimary":   True,
            "isActive":    True,
        },

        "license": {
            "licenseNumber":    "THOM-960615-89036",
            "licenseCategory":  None,
            "licenseCountryId": 1,
            "licenseStateId":   2,
            "issueDate":        None,
            "expiryDate":       "2099-03-25",
        },

        "insurance": {
            "insuranceProviderId": insurance_provider_id,
            "policyNumber":        None,
            "insuranceCountryId":  1,
            "insuranceStateId":    2,
            "insuredName":         None,
            "expiryDate":          None,
        },
    })

    store.save("customer_1", customer_id)

    assert_true(isinstance(customer_id, int), "Response should be a customer ID (integer)")
    assert_true(customer_id > 0,             "Customer ID should be a positive integer")
