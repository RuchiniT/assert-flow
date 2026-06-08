from core.api import create
from core.assertions import assert_true
from core.code import get_code


async def test_setup_vehicle(clients, store):
    """
    Creates a base vehicle for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    code = await get_code(clients.asset, '/vehicles/code', 'ASSET')

    model_id        = store.get("model_1")
    vehicle_type_id = store.get("vehicle_type_1")
    vendor_id       = store.get("vendor_1")

    vehicle_id = await create(clients.asset, '/vehicles', {
        "code":    code,
        "makeId":  326,
        "make":    "Mazda",
        "modelId": model_id,
        "model":   "Demio DW",
        "vehicleTypeId":   vehicle_type_id,
        "vinNumber":       "JM1DE1W38G0312475",
        "year":            2022,
        "color":           "Silver",
        "numberOfdoors":   4,
        "cylinders":       4,
        "odometer":        15000,
        "startOdometer":   0,
        "fuelType":        "Gasoline-Regular",
        "fuelTankSize":    "43",
        "fuelLevel":       "Full",
        "transmissionType": "Automatic",
        "trim":            "",
        "licenseNo":       "AFLO 001",
        "licenseExpiryDate": "2027-12-31",
        "licenseStateId":  None,
        "vehicleUsageType": "Standard",
        "dailyPlannerNote": "",
        "locationId":      None,
        "owningLocationId": None,
        "countryId":       2,
        "spotNumber":      "",
        "generateDefaultSchedule": False,
        "statusId":        1,
        "isActive":        True,

        "vehicleFinanceRequest": {
            "type":            "lease",
            "leaseExpiryDate": "2027-12-31",
            "amount":          25000,
            "vendorId":        vendor_id,
            "interest":        None,
            "payout":          None,
            "leaseTerms":      None,
            "depreciationPercentage":  None,
            "depreciationPercentage2": None,
            "depreciationPercentage3": None,
            "depreciationPercentage4": None,
            "depreciationPercentage5": None,
            "downPayment":     None,
            "monthlyPayment":  None,
            "spotNumber":      None,
        },
    })

    store.save("vehicle_1", vehicle_id)

    assert_true(isinstance(vehicle_id, int), "Response should be a vehicle ID (integer)")
    assert_true(vehicle_id > 0,             "Vehicle ID should be a positive integer")
