"""
Shared fixtures for all tests.
Service clients are available via the session-scoped `clients` fixture (defined in root conftest.py).

    clients.customer   → Customer service
    clients.contract   → Contract service
    clients.asset      → Asset service
    clients.security   → Security service
    clients.booking    → Booking service
    clients.client     → Client service
    clients.location   → Location service

The `registry` fixture (autouse) automatically cleans up any resource
created with registry=registry in core.api.create().
"""
