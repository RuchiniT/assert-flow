"""
Common component for fetching generated entity codes from the API.

Used heavily across multiple services — any entity that requires a code
before creation should call get_code() first.

Usage:
    from core.code import get_code

    code = await get_code(clients.customer, '/customers/code', 'CUSTOMER')
    code = await get_code(clients.booking,  '/bookings/code',  'BOOKING')
"""
import httpx


async def get_code(
    client: httpx.AsyncClient,
    endpoint: str,
    entity_type: str,
) -> str:
    """
    POST to the code generation endpoint and return the generated code string.

    Args:
        client:      The service client to use (e.g. clients.customer)
        endpoint:    Code endpoint path (e.g. '/customers/code')
        entity_type: Entity type string (e.g. 'CUSTOMER', 'BOOKING')
    """
    response = await client.post(endpoint, json={
        "existingCode":    None,
        "entityType":      entity_type,
        "primaryKeyValue": None,
    })
    if response.is_error:
        try:
            body = response.json()
        except Exception:
            body = response.text
        raise httpx.HTTPStatusError(
            f"HTTP {response.status_code} fetching code for '{entity_type}'\nResponse body: {body}",
            request=response.request,
            response=response,
        )
    return response.json()["generatedCode"]
