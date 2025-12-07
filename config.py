import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN")
    API_BASE_URL: str = os.getenv("API_BASE_URL", "https://example.com")
    REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "30"))
    USE_MOCK_API: bool = os.getenv("USE_MOCK_API", "false").lower() == "true"

config = Config()