# src/air_trail_mcp/config.py
from pathlib import Path

from pydantic_settings import BaseSettings


# Load from .env file in project root
project_root = Path(__file__).parent.parent


class AirTrailConfig(BaseSettings):
    airtrail_api_key: str
    airtrail_user_id: str
    airtrail_base_url: str = "http://airtrail:3000/api"
    airtrail_adsbdb_url: str = "https://api.adsbdb.com/v0/callsign"
    timeout: int = 30

    class Config:
        env_file = project_root / ".env"
