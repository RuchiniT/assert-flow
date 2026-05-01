from typing import Any, Callable, Awaitable, Optional
import httpx


class ResourceRegistry:
    """Tracks teardown callbacks for resources created during a test."""

    def __init__(self) -> None:
        self._teardowns: list[Callable[[], Awaitable[Any]]] = []

    def register(self, teardown: Callable[[], Awaitable[Any]]) -> None:
        self._teardowns.append(teardown)

    async def cleanup(self) -> None:
        for fn in reversed(self._teardowns):
            try:
                await fn()
            except Exception:
                pass
        self._teardowns.clear()


class FactoryBase:
    """Base class for domain factories that create resources via the API."""

    def __init__(self, client: httpx.AsyncClient, registry: ResourceRegistry) -> None:
        self.client = client
        self.registry = registry

    async def create(
        self,
        endpoint: str,
        payload: dict[str, Any],
        *,
        id_key: str = "id",
        cleanup_endpoint: Optional[str] = None,
    ) -> dict[str, Any]:
        """POST to endpoint, register DELETE for cleanup, return response body."""
        response = await self.client.post(endpoint, json=payload)
        response.raise_for_status()
        data = response.json()

        resource_id = data.get(id_key)
        if resource_id is not None:
            url = cleanup_endpoint or f"{endpoint}/{resource_id}"
            self.registry.register(lambda u=url: self.client.delete(u))

        return data
