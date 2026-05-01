from core.api import create
from core.assertions import assert_true
from core.code import get_code
from core.random_data import (
    unique_first_name, unique_last_name, unique_email, unique_phone,
    unique_postal_code, unique_street, unique_license_number,
    unique_passport_number, unique_id_number, unique_policy_number,
    date_of_birth, past_date, future_date,
    card_number, card_expiry_year, card_expiry_month, card_cvn,
)


async def test_create_customer(clients, store, registry):
    """
    Create a customer with all sub-resources (address, license, insurance, credit card).
    Uses insurance_provider_1 from test_data store.
    All personal data is randomly generated — fully re-runnable.
    """
    first_name = unique_first_name()
    last_name  = unique_last_name()
    card_type  = "visa"

    # Step 1: Get a generated customer code from the API
    code = await get_code(clients.customer, '/customers/code', 'CUSTOMER')

    # Step 2: Pull pre-existing reference IDs from test_data store
    insurance_provider_id = store.get("insurance_provider_1")

    # Step 3: Create customer
    payload = {
        "code":            code,
        "firstName":       first_name,
        "lastName":        last_name,
        "email":           unique_email(),
        "phone":           unique_phone(),
        "cPhone":          unique_phone(),
        "bPhone":          unique_phone(),
        "idNumber":        unique_id_number(),
        "passportNumber":  unique_passport_number(),
        "dateOfBirth":     date_of_birth(age=30),
        "companyName":     "Ontario Tech Solutions",
        "employerAddress": f"{unique_street()}, Toronto, ON",
        "employerPhone":   unique_phone(),
        "isActive":        True,
        "isPrimary":       True,

        "address": {
            "addressType": "main",
            "street":      unique_street(),
            "city":        "Toronto",
            "stateId":     2,
            "countryId":   1,
            "postalCode":  unique_postal_code(),
            "isPrimary":   True,
            "isActive":    True,
        },

        "license": {
            "licenseNumber":   unique_license_number(),
            "licenseCategory": "G",
            "licenseCountryId": "1",
            "licenseStateId":   "2",
            "issueDate":       past_date(years=5),
            "expiryDate":      future_date(years=4),
        },

        "insurance": {
            "insuranceProviderId": insurance_provider_id,
            "policyNumber":        unique_policy_number(),
            "insuranceCountryId":  "1",
            "insuranceStateId":    "2",
            "insuredName":         f"{first_name} {last_name}",
            "expiryDate":          future_date(years=1),
        },

        "creditCard": {
            "cardNumber":       card_number(card_type),
            "nameOnCard":       f"{first_name} {last_name}",
            "expiryYear":       str(card_expiry_year(years_ahead=3)),
            "expiryMonth":      str(card_expiry_month()),
            "cvn":              card_cvn(card_type),
            "cardType":         card_type,
            "billingPostalCode": unique_postal_code(),
            "isPrimary":        True,
        },
    }

    customer_id = await create(clients.customer, '/customers', payload, registry=registry)

    assert_true(isinstance(customer_id, int), "Response should be a customer ID (integer)")
    assert_true(customer_id > 0,             "Customer ID should be a positive integer")
