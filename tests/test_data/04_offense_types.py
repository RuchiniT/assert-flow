from core.api import create
from core.assertions import assert_true


async def test_setup_offense_type(clients, store):
    """
    Creates base offense type data for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    offense_type_id = await create(clients.contract, '/contracts/offenseTypes', {
        "offenseName": "Speeding",
        "description": "Exceeding the posted speed limit",
    })

    store.save("offense_type_1", offense_type_id)

    assert_true(isinstance(offense_type_id, int), "Response should be an offense type ID (integer)")
    assert_true(offense_type_id > 0,             "Offense type ID should be a positive integer")
