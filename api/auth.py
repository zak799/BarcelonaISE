import secrets

from fastapi import HTTPException

from config import API_KEY


def authenticate(api_key):
    if not api_key or not secrets.compare_digest(api_key, API_KEY):
        raise HTTPException(
            status_code=401, detail="Invalid API key"
        )  # very very bad security dw abt it.
