# Text Token API

A small FastAPI application that splits submitted text into whitespace-delimited
tokens and returns a SHA-256 checksum of the original text.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

Start the application with Uvicorn:

```bash
uvicorn main:app --reload
```

The API is available at <http://127.0.0.1:8000>. Interactive documentation is
available at <http://127.0.0.1:8000/docs>.

## Generate tokens

Send a POST request to `/generate` with a JSON body containing a `text` field:

```bash
curl -X POST http://127.0.0.1:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"text":"hello from FastAPI"}'
```

The response contains the whitespace-delimited tokens and the SHA-256 checksum
of the exact UTF-8 input text:

```json
{
  "tokens": ["hello", "from", "FastAPI"],
  "checksum": "..."
}
```

The root endpoint returns a personalized welcome message. The `/generate`
request and response schemas are documented in the interactive API docs.

## Tests

Run the API tests with:

```bash
pytest
```
