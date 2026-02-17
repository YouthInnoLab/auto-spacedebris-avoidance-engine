from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Autonomous Space Debris Avoidance Engine"
    app_env: str = "dev"
    api_prefix: str = "/api/v1"

    # Safety defaults (meters)
    conjunction_distance_threshold_m: float = 10_000.0

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
