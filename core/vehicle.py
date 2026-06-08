"""
Common helpers for fetching vehicle data.

    get_vehicle()          — fetch a single vehicle by ID from the asset service
    get_random_make()      — pick a random make from the catalog
    get_random_model()     — pick a random model for a given make from the catalog
    get_random_vehicle_type() — pick a random vehicle type from the catalog

Usage:
    from core.vehicle import get_vehicle, get_random_make, get_random_model, get_random_vehicle_type

    vehicle = await get_vehicle(clients.asset, vehicle_id)
    vehicle["fuelType"]       # "Gasoline-Regular"
    vehicle["odometer"]       # 15000
    vehicle["fuelLevel"]      # "Full"

    make_id, make_name           = await get_random_make(clients.vehicle_catalog)
    model_id, model_name         = await get_random_model(clients.vehicle_catalog, make_id)
    vehicle_type_id, type_name   = await get_random_vehicle_type(clients.vehicle_catalog)

Note: Always call get_random_make() before get_random_model() — the model
list depends on the make.
"""
import random
from typing import Any, Tuple

import httpx

from core.api import get_one
from core.config import get_settings


async def get_vehicle(client: httpx.AsyncClient, asset_id: int) -> dict[str, Any]:
    """
    Fetch full vehicle details by ID from the asset service.
    Returns the complete response object — use any fields you need.
    """
    return await get_one(client, f'/vehicles/{asset_id}')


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
