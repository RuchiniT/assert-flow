from core.api import create
from core.assertions import assert_true
from core.config import get_settings


async def test_setup_source(clients, store):
    """
    Creates a base source entry for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    cfg = get_settings()

    source_id = await create(clients.client, '/sources', {
        "clientId":   int(cfg.client_id),
        "sourceType": "AssertFlow",
        "module":     None,
    })

    store.save("source_1", source_id)

    assert_true(isinstance(source_id, int), "Response should be a source ID (integer)")
    assert_true(source_id > 0,             "Source ID should be a positive integer")
