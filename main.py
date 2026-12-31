"""FastAPI application for tokenizing text and calculating its checksum."""

from hashlib import sha256

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Text Token API",
    description="Split submitted text into tokens and return its SHA-256 checksum.",
    version="1.0.0",
)


class TextRequest(BaseModel):
    """Request body for generating tokens from text."""

    text: str


class GenerateResponse(BaseModel):
    """Tokens extracted from the submitted text and its checksum."""

    tokens: list[str]
    checksum: str


@app.get("/", summary="Welcome")
def welcome() -> dict[str, str]:
    """Return a personalized welcome message."""
    return {"message": "Welcome, Dhananjay! Submit text to generate tokens and a checksum."}


@app.post(
    "/generate",
    response_model=GenerateResponse,
    summary="Generate tokens and checksum",
    description=(
        "Accepts a JSON object with a `text` string, splits it on whitespace, "
        "and returns the resulting tokens along with the text's SHA-256 checksum."
    ),
)
def generate(request: TextRequest) -> GenerateResponse:
    """Generate whitespace-delimited tokens and a SHA-256 checksum."""
    return GenerateResponse(
        tokens=request.text.split(),
        checksum=sha256(request.text.encode("utf-8")).hexdigest(),
    )
