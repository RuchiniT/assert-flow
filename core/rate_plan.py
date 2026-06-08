"""
Rate plan helpers — fetch vehicle rate plans.

Usage:
    from core.rate_plan import get_rate_plan

    rate_plan = await get_rate_plan(clients.rate, rate_plan_id)

    # Common field access
    rate_plan["daily"]
    rate_plan["excessMileageCharge"]
    rate_plan["dailyMileageAllowance"]
"""
from typing import Any

import httpx

from core.api import get_one


async def get_rate_plan(client: httpx.AsyncClient, rate_plan_id: int) -> dict[str, Any]:
    """
    Fetch full rate plan details by ID.
    Returns the complete response object — use any fields you need.
    """
    return await get_one(client, f'/vehicleRatePlans/{rate_plan_id}')
