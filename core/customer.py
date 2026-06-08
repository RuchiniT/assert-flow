"""
Customer helpers — fetch and work with customer records.

Usage:
    from core.customer import get_customer

    customer = await get_customer(clients.customer, customer_id)

    # Common field access
    customer["firstName"]
    customer["license"]["licenseNumber"]
    customer["insurance"]["insuranceProviderId"]
    customer["primaryAddress"]["street"]
"""
from typing import Any

import httpx

from core.api import get_one


async def get_customer(client: httpx.AsyncClient, customer_id: int) -> dict[str, Any]:
    """
    Fetch full customer details by ID.
    Returns the complete response object — use any fields you need.
    """
    return await get_one(client, f'/customers/{customer_id}')
