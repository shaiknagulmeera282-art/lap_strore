import os
from pathlib import Path
from dotenv import load_dotenv

from slowapi import Limiter
from slowapi.util import get_remote_address

# Load project environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)

# Create rate limiter using Redis storage
limiter = Limiter(
    key_func=get_remote_address,
    storage_uri=REDIS_URL
)