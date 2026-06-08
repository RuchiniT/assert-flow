from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # Auth
    auth_url: str
    auth_email: str
    auth_password: str

    # Microservices
    customer_url: str
    contract_url: str
    asset_url: str
    security_url: str
    booking_url: str
    client_url: str
    location_url: str
    lookup_url: str
    vehicle_catalog_url: str
    rate_url: str

    # Shared test data
    client_id: str


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
