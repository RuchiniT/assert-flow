from typing import Optional
import httpx


def build_client(base_url: str, token: Optional[str] = None) -> httpx.AsyncClient:
    headers: dict[str, str] = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return httpx.AsyncClient(
        base_url=base_url,
        headers=headers,
        timeout=30.0,
    )
