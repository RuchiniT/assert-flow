from core.api import create
from core.assertions import assert_true
from core.code import get_code
from core.customer import get_customer
from core.random_data import future_datetime
from core.rate_plan import get_rate_plan


async def test_create_booking(clients, store, registry):
    """
    Create a vehicle booking with rate plan, insurance, and location details.
    Customer fields are fetched live from the customer service — no hardcoded values.
    Dates are randomly generated in the future — fully re-runnable.
    """
    reference_id = await get_code(clients.booking, '/vehicle-bookings/code', 'BOOKING')

    customer_id     = store.get("customer_1")
    vehicle_type_id = store.get("vehicle_type_1")
    vehicle_id      = store.get("vehicle_1")
    rate_plan_id    = store.get("rate_plan_1")
    location_id     = store.get("location_1")

    customer   = await get_customer(clients.customer, customer_id)
    license    = customer["license"]
    insurance  = customer["insurance"]
    rate_plan  = await get_rate_plan(clients.rate, rate_plan_id)

    start_date = future_datetime(days=1)
    end_date   = future_datetime(days=2)

    booking_id = await create(clients.booking, '/vehicle-bookings?action=CreateNew', {
        "referenceId":          reference_id,
        "externalReferenceId":  None,
        "customerId":           customer_id,
        "source":               "2",
        "jobName":              None,
        "firstName":            customer["firstName"],
        "lastName":             customer["lastName"],
        "email":                customer["email"],
        "phone":                customer["phone"],
        "dateOfBirth":          customer["dateOfBirth"][:10],
        "assetSpecTypeId":      vehicle_type_id,
        "assetId":              vehicle_id,
        "statusId":             100,
        "assetRatePlanId":      rate_plan_id,
        "startDate":            start_date,
        "endDate":              end_date,
        "startLocationId":      location_id,
        "endLocationId":        location_id,
        "pickupAddressOverride":  None,
        "dropoffAddressOverride": None,

        "canceledDate":      None,
        "cancelationCharge": None,
        "discountAmount":    None,
        "PromotionId":       None,
        "PromoCode":         None,
        "PromotionType":     None,
        "PromoValue":        None,
        "PromotionAmount":   0,
        "isActive":          True,

        "bookingRate": {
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
            "yearlyQty":       None,
            "weekendQty":      None,
            "assetBookingRateSpec": {
                "excessHourly":          rate_plan["excessHourly"],
                "excessDaily":           rate_plan["excessDaily"],
                "excessHourlyQty":       None,
                "excessDailyQty":        None,
                "excessMileageCharge":   rate_plan["excessMileageCharge"],
                "fuelCharge":            rate_plan["fuelCharge"],
                "fuelQty":               None,
                "dailyMileageAllowance": rate_plan["dailyMileageAllowance"],
            },
        },

        "licenseNumber":     license["licenseNumber"],
        "licenseExpiryDate": license["expiryDate"],
        "licenseCountryId":  license["licenseCountryId"],
        "licenseStateId":    license["licenseStateId"],
        "quoteExpiredDate":  None,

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
        "referral":              None,
        "additionalDrivers":     [],
        "advancePaid":           None,
        "preAdjustment":         None,
        "postAdjustment":        None,
        "advancePaymentMethod":  None,
        "depositAmount":         None,
        "depositPaymentMethod":  None,
        "allowOverpayment":      False,
    }, registry=registry)

    assert_true(isinstance(booking_id, int), "Response should be a booking ID (integer)")
    assert_true(booking_id > 0,              "Booking ID should be a positive integer")
