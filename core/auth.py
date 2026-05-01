import httpx
from core.config import get_settings


async def get_token() -> str:
    cfg = get_settings()
    async with httpx.AsyncClient(base_url=cfg.auth_url, timeout=30.0) as client:
        response = await client.post(
            "/users/login",
            json={
                "userName": cfg.auth_email,
                "userPassword": cfg.auth_password,
            },
        )
        response.raise_for_status()
        return response.json()["token"]
