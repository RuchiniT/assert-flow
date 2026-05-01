"""
Simple async HTTP verbs for use directly inside test cases.

    create()  → POST   — creates a resource, optionally registers cleanup
    get_one() → GET    — fetch a single resource by endpoint path
    get_all() → GET    — fetch a collection with optional query params
    update()  → PUT    — replace a resource
    patch()   → PATCH  — partial update
    remove()  → DELETE

Usage:
    from core.api import create, get_one, get_all, update, remove

    # test_data — create base data, save ID for later reference
    location_id = await create(clients.location, '/locations', {...})
    store.save("location_1", location_id)

    # basic_flow / e2e — random data, auto-cleaned after the test
    location_id = await create(clients.location, '/locations', {...},
                               registry=registry)
"""
from typing import Any, Optional

import httpx

from factories.base import ResourceRegistry


def _raise_for_status(response: httpx.Response) -> None:
    """Like raise_for_status() but includes the response body in the error."""
    if response.is_error:
        try:
            body = response.json()
        except Exception:
            body = response.text
        raise httpx.HTTPStatusError(
            f"HTTP {response.status_code} for url '{response.url}'\nResponse body: {body}",
            request=response.request,
            response=response,
        )


async def create(
    client: httpx.AsyncClient,
    endpoint: str,
    payload: dict[str, Any],
    *,
    registry: Optional[ResourceRegistry] = None,
) -> Any:
    """
    POST to endpoint and return the response body.
    Pass registry=registry to auto-delete the resource after the test.
    """
    response = await client.post(endpoint, json=payload)
    _raise_for_status(response)
    data = response.json()

    if registry is not None:
        resource_id = data if isinstance(data, int) else (
            data.get("id") if isinstance(data, dict) else None
        )
        if resource_id is not None:
            cleanup_url = f"{endpoint}/{resource_id}"
            registry.register(lambda u=cleanup_url: client.delete(u))

    return data


async def get_one(client: httpx.AsyncClient, endpoint: str) -> Any:
    """GET a single resource. Include the ID in the endpoint path."""
    response = await client.get(endpoint)
    _raise_for_status(response)
    return response.json()


async def get_all(
    client: httpx.AsyncClient,
    endpoint: str,
    **params: Any,
) -> Any:
    """GET a collection. Pass query parameters as keyword arguments."""
    response = await client.get(endpoint, params=params or None)
    _raise_for_status(response)
    return response.json()


async def update(
    client: httpx.AsyncClient,
    endpoint: str,
    payload: dict[str, Any],
) -> Any:
    """PUT to endpoint and return the response body."""
    response = await client.put(endpoint, json=payload)
    _raise_for_status(response)
    return response.json()


async def patch(
    client: httpx.AsyncClient,
    endpoint: str,
    payload: dict[str, Any],
) -> Any:
    """PATCH to endpoint and return the response body."""
    response = await client.patch(endpoint, json=payload)
    _raise_for_status(response)
    return response.json()


async def remove(client: httpx.AsyncClient, endpoint: str) -> None:
    """DELETE from endpoint."""
    response = await client.delete(endpoint)
    _raise_for_status(response)
