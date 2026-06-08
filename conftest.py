from typing import NamedTuple

import httpx
import pytest
import pytest_asyncio

from core.auth import get_token
from core.client import build_client
from core.config import get_settings
from core.store import TestStore
from factories.base import ResourceRegistry

# ── Suite execution order ──────────────────────────────────────────────────────
# test_data → basic_flow → e2e
# Files within each suite run in alphabetical order (01_, 02_, ...)

SUITE_ORDER = ["test_data", "basic_flow", "e2e"]


def pytest_collection_modifyitems(items: list) -> None:
    def suite_priority(item: pytest.Item) -> int:
        path = str(item.fspath)
        for i, suite in enumerate(SUITE_ORDER):
            if f"/{suite}/" in path:
                return i
        return len(SUITE_ORDER)

    items.sort(key=suite_priority)


# ── Session fixtures ───────────────────────────────────────────────────────────

class Clients(NamedTuple):
    customer:        httpx.AsyncClient
    contract:        httpx.AsyncClient
    asset:           httpx.AsyncClient
    security:        httpx.AsyncClient
    booking:         httpx.AsyncClient
    client:          httpx.AsyncClient
    location:        httpx.AsyncClient
    lookup:          httpx.AsyncClient
    vehicle_catalog: httpx.AsyncClient
    rate:            httpx.AsyncClient


@pytest_asyncio.fixture(scope="session")
async def auth_token() -> str:
    return await get_token()


@pytest_asyncio.fixture(scope="session")
async def clients(auth_token: str) -> Clients:
    cfg = get_settings()
    return Clients(
        customer=build_client(cfg.customer_url, auth_token),
        contract=build_client(cfg.contract_url, auth_token),
        asset    =build_client(cfg.asset_url,    auth_token),
        security =build_client(cfg.security_url, auth_token),
        booking  =build_client(cfg.booking_url,  auth_token),
        client   =build_client(cfg.client_url,   auth_token),
        location        =build_client(cfg.location_url,        auth_token),
        lookup          =build_client(cfg.lookup_url,          auth_token),
        vehicle_catalog =build_client(cfg.vehicle_catalog_url, auth_token),
        rate            =build_client(cfg.rate_url,            auth_token),
    )


@pytest.fixture(scope="session")
def store() -> TestStore:
    """
    Persistent named store for IDs created by test_data scripts.
    Reads .test_store.json on startup — available to all suites.
    """
    return TestStore()


# ── Per-test fixtures ──────────────────────────────────────────────────────────

@pytest.fixture(autouse=True)
async def registry() -> ResourceRegistry:
    """
    Auto-cleanup for resources created within a single test.
    Use create(..., registry=registry) for data that should not outlive the test.
    """
    r = ResourceRegistry()
    yield r
    await r.cleanup()
