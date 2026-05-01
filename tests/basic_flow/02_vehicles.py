from core.api import create
from core.assertions import assert_true
from core.code import get_code
from core.vehicle import get_random_make, get_random_model, get_random_vehicle_type
from core.random_data import (
    future_date,
    random_vehicle_year, random_color, random_doors, random_cylinders,
    random_odometer, random_vin, random_license_plate, random_amount,
)


async def test_create_vehicle(clients, store, registry):
    """
    Create a vehicle with finance, make/model, VIN, licence and location details.
    Make → Model are fetched live from the catalog so they're always consistent.
    All data is randomly generated — fully re-runnable.
    """
    # Step 1: Get generated asset code
    code = await get_code(clients.asset, '/vehicles/code', 'ASSET')

    # Step 2: Fetch random catalog data — model must belong to the selected make
    make_id,  make_name  = await get_random_make(clients.vehicle_catalog)
    model_id, model_name = await get_random_model(clients.vehicle_catalog, make_id)
    vehicle_type_id, _   = await get_random_vehicle_type(clients.vehicle_catalog)

    # Step 3: Pull vendor ID from test_data store
    vendor_id = store.get("vendor_1")

    # Step 4: Create vehicle
    vehicle_id = await create(clients.asset, '/vehicles', {
        "code":    code,
        "makeId":  make_id,
        "make":    make_name,
        "modelId": model_id,
        "model":   model_name,
        "vehicleTypeId":   vehicle_type_id,
        "vinNumber":       random_vin(),
        "year":            random_vehicle_year(),
        "color":           random_color(),
        "numberOfdoors":   random_doors(),
        "cylinders":       random_cylinders(),
        "odometer":        random_odometer(),
        "startOdometer":   0,
        "fuelType":        "Gasoline-Regular",
        "fuelTankSize":    "43",
        "fuelLevel":       "Full",
        "transmissionType": "Automatic",
        "trim":            "",
        "licenseNo":       random_license_plate(),
        "licenseExpiryDate": future_date(years=1),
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
            "leaseExpiryDate": future_date(years=3),
            "amount":          random_amount(),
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
    }, registry=registry)

    assert_true(isinstance(vehicle_id, int), "Response should be a vehicle ID (integer)")
    assert_true(vehicle_id > 0,             "Vehicle ID should be a positive integer")
