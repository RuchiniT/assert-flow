"""
Common helpers for fetching vehicle reference data from the catalog service.

All three methods pick a random item from the live catalog so tests use
real makes/models/types that exist in the system.

Usage:
    from core.vehicle import get_random_make, get_random_model, get_random_vehicle_type

    make_id, make_name           = await get_random_make(clients.vehicle_catalog)
    model_id, model_name         = await get_random_model(clients.vehicle_catalog, make_id)
    vehicle_type_id, type_name   = await get_random_vehicle_type(clients.vehicle_catalog)

Note: Always call get_random_make() before get_random_model() — the model
list depends on the make.
"""
import random
from typing import Tuple

import httpx

from core.config import get_settings


async def get_random_make(client: httpx.AsyncClient) -> Tuple[int, str]:
    """Fetch all makes for the client and return a random (makeId, name)."""
    cfg = get_settings()
    response = await client.get('/makes', params={"clientId": cfg.client_id})
    response.raise_for_status()
    makes = response.json()
    chosen = random.choice(makes)
    return chosen["makeId"], chosen["name"]


async def get_random_model(
    client: httpx.AsyncClient,
    make_id: int,
) -> Tuple[int, str]:
    """
    Fetch all models for the given make and return a random (modelId, name).
    Always pass the makeId returned by get_random_make() to ensure consistency.
    """
    cfg = get_settings()
    response = await client.get(
        f'/clients/{cfg.client_id}/models',
        params={"makeId": make_id},
    )
    response.raise_for_status()
    models = response.json()
    chosen = random.choice(models)
    return chosen["modelId"], chosen["name"]


async def get_random_vehicle_type(client: httpx.AsyncClient) -> Tuple[int, str]:
    """Fetch all vehicle types for the client and return a random (vehicleTypeId, name)."""
    cfg = get_settings()
    response = await client.get('/VehicleTypes', params={"clientId": cfg.client_id})
    response.raise_for_status()
    types = response.json()
    chosen = random.choice(types)
    return chosen["vehicleTypeId"], chosen["name"]
