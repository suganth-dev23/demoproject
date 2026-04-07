# name=main.py
"""
FastAPI app that accepts a JSON body with a single field `text` and returns a SHA-256 checksum
along with a personalized welcome note for Suganth, text length and server timestamp.
"""
from typing import Dict
from fastapi import FastAPI, status
from pydantic import BaseModel, Field
import hashlib
from datetime import datetime, timezone

app = FastAPI(
    title="demoproject API",
    description="Accepts JSON with a single field `text` and returns SHA-256 checksum with a welcome note for Suganth.",
    version="1.0.0",
)


class TextInput(BaseModel):
    """Request model: JSON body must contain a `text` field (string)."""
    text: str = Field(..., description="Text input to compute checksum for")


@app.post(
    "/generate",
    response_model=Dict,
    status_code=status.HTTP_200_OK,
    summary="Generate SHA-256 checksum",
    description=(
        "Accepts JSON with a single field `text` and returns:\n"
        "- welcome_note: personalized greeting for Suganth\n"
        "- checksum: SHA-256 hex digest of the provided text\n"
        "- text_length: number of characters in the provided text\n"
        "- timestamp: server UTC timestamp in ISO 8601 format\n"
    ),
)
async def generate(payload: TextInput) -> Dict:
    """
    POST /generate
    1) Validate request body (Pydantic TextInput).
    2) Compute SHA-256 checksum of the UTF-8 encoded text.
    3) Return structured JSON with welcome note, checksum, text length, and timestamp.
    """
    text_value = payload.text

    # Compute SHA-256 checksum (hex string)
    checksum = hashlib.sha256(text_value.encode("utf-8")).hexdigest()

    # Compute text length (characters)
    length = len(text_value)

    # Current UTC timestamp in ISO 8601 format (with timezone)
    timestamp = datetime.now(tz=timezone.utc).isoformat()

    # Customized welcome message for Suganth
    welcome = "Welcome Suganth! Thanks for using our API."

    # Return response (FastAPI will document this automatically)
    return {
        "welcome_note": welcome,
        "checksum": checksum,
        "text_length": length,
        "timestamp": timestamp,
    }
