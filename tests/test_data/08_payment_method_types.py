from core.api import create
from core.assertions import assert_true


async def test_setup_payment_method_type(clients, store):
    """
    Creates a base payment method type for this environment.
    Run once manually — ID is saved to .test_store.json.
    """
    payment_method_type_id = await create(clients.client, '/paymentMethodTypes', {
        "name": "AssertFlow Pay",
    })

    store.save("payment_method_type_1", payment_method_type_id)

    assert_true(isinstance(payment_method_type_id, int), "Response should be a payment method type ID (integer)")
    assert_true(payment_method_type_id > 0,             "Payment method type ID should be a positive integer")
