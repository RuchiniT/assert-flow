from core.api import create
from core.assertions import assert_true
from core.code import get_code
from core.customer import get_customer
from core.random_data import future_datetime
from core.rate_plan import get_rate_plan
from core.vehicle import get_vehicle


async def test_create_contract(clients, store, registry):
    """
    Create a vehicle contract (checkout) with rate plan, insurance, and billing details.
    Customer and rate plan fields are fetched live — no hardcoded values where avoidable.
    Dates are randomly generated in the future — fully re-runnable.
    """
    reference_id = await get_code(clients.contract, '/vehicle-contracts/code', 'CONTRACT')

    customer_id     = store.get("customer_1")
    vehicle_type_id = store.get("vehicle_type_1")
    vehicle_id      = store.get("vehicle_1")
    rate_plan_id    = store.get("rate_plan_1")
    location_id     = store.get("location_1")

    customer  = await get_customer(clients.customer, customer_id)
    license   = customer["license"]
    insurance = customer["insurance"]
    address   = customer["primaryAddress"]
    rate_plan = await get_rate_plan(clients.rate, rate_plan_id)
    vehicle   = await get_vehicle(clients.asset, vehicle_id)

    start_date = future_datetime(days=1)
    end_date   = future_datetime(days=2)

    contract_id = await create(clients.contract, '/vehicle-contracts?action=Checkout', {
        "referenceId":          reference_id,
        "customerId":           customer_id,
        "assetSpecTypeId":      vehicle_type_id,
        "assetId":              vehicle_id,
        "source":               2,
        "jobName":              None,
        "assetRatePlanId":      rate_plan_id,
        "startDate":            start_date,
        "endDate":              end_date,
        "deliveryDate":         start_date,
        "startLocationId":      location_id,
        "endLocationId":        location_id,
        "pickupAddressOverride":  None,
        "dropoffAddressOverride": None,
        "discountAmount":         None,
        "PromotionId":            None,
        "PromoCode":              None,
        "PromotionType":          None,
        "PromoValue":             None,
        "PromotionAmount":        0,
        "isActive":               True,

        "contractRate": {
            "assetRatePlanId": rate_plan["assetRatePlanId"],
            "hourly":          rate_plan["hourly"],
            "halfDay":         rate_plan["halfDay"],
            "daily":           rate_plan["daily"],
            "weekly":          rate_plan["weekly"],
            "monthly":         rate_plan["monthly"],
            "yearly":          rate_plan["yearly"],
            "weekend":         rate_plan["weekend"],
            "customRate":      rate_plan["customRate"],
            "hourlyQty":       None,
            "dailyQty":        1,
            "weeklyQty":       None,
            "monthlyQty":      None,
            "yearlyQty":       0,
            "weekendQty":      None,
            "assetContractRateSpec": {
                "excessHourly":           rate_plan["excessHourly"],
                "excessDaily":            rate_plan["excessDaily"],
                "excessHourlyQty":        None,
                "excessDailyQty":         None,
                "excessMileageCharge":    rate_plan["excessMileageCharge"],
                "fuelCharge":             rate_plan["fuelCharge"],
                "chargingCost":           0,
                "totChargingCharge":      None,
                "fuelQty":                None,
                "fuelType":               vehicle["fuelType"],
                "dailyMileageAllowance":  rate_plan["dailyMileageAllowance"],
                "weeklyMileageAllowance": rate_plan["weeklyMileageAllowance"],
                "monthlyMileageAllowance": rate_plan["monthlyMileageAllowance"],
                "hasUnlimitedMileage":    None,
            },
        },

        "licenseNumber":     license["licenseNumber"],
        "licenseExpiryDate": license["expiryDate"],
        "licenseCountryId":  license["licenseCountryId"],
        "licenseStateId":    license["licenseStateId"],
        "contractType":      "Retail",
        "startOdometer":     vehicle["odometer"],
        "endOdometer":       vehicle["odometer"],
        "startFuelLevel":    "Full",
        "endFuelLevel":      "Full",

        "referral":               None,
        "additionalDrivers":      [],
        "contractDriverRequest":  None,

        "billingRequests": [
            {
                "billingBy":  "Customer",
                "name":       f"{customer['firstName']} {customer['lastName']}",
                "email":      customer["email"],
                "phone":      customer["phone"],
                "street":     address["street"],
                "countryId":  address["countryId"],
                "stateId":    address["stateId"],
                "city":       address["city"],
                "postalCode": address["postalCode"],
            },
        ],

        "claimRequest": {},

        "insuranceRequest": {
            "expiryDate":          insurance["expiryDate"],
            "notes":               insurance["notes"],
            "insuredName":         insurance["insuredName"],
            "policyNumber":        insurance["policyNumber"],
            "insuranceProviderId": insurance["insuranceProviderId"],
            "insuranceCountryId":  insurance["insuranceCountryId"],
            "insuranceStateId":    insurance["insuranceStateId"],
        },

        "airportInfo":           {},
        "advancePaid":           None,
        "preAdjustment":         None,
        "postAdjustment":        None,
        "advancePaymentMethod":  None,
        "depositAmount":         None,
        "depositPaymentMethod":  None,
        "seasonalRates":         [],
        "applySeasonalRates":    False,
        "saveCardId":            0,
        "allowOverpayment":      False,
    }, registry=registry)

    assert_true(isinstance(contract_id, int), "Response should be a contract ID (integer)")
    assert_true(contract_id > 0,              "Contract ID should be a positive integer")
