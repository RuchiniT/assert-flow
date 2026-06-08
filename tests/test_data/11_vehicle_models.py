from core.api import create
from core.assertions import assert_true
from core.config import get_settings


async def test_setup_vehicle_model(clients, store):
    """
    Creates a base vehicle model for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    cfg = get_settings()

    model_id = await create(clients.vehicle_catalog, '/models', {
        "clientId": cfg.client_id,
        "makeId":   326,
        "name":     "Demio DW",
    })

    store.save("model_1", model_id)

    assert_true(isinstance(model_id, int), "Response should be a model ID (integer)")
    assert_true(model_id > 0,              "Model ID should be a positive integer")
