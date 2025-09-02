# Looking Glass Demo Backend

A minimal FastAPI server that accepts forwarded form requests and returns candidate answers.

## Run

```bash
cd demo
uv run uvicorn app.main:app --reload --port 8010 --host 0.0.0.0
```

Health check: `GET http://localhost:8010/health`

## Connect the main backend

Set the backend to forward to this demo server by exporting:

```bash
export CLIENT_BACKEND_URL="http://localhost:8010/"
```

Then create a filing from the main backend; it will POST the form payload here and store the returned candidate answers.

## Response shape

The endpoint `POST /` accepts:

```json
{
  "form_id": 1,
  "backend_selector": {},
  "fields": [{
    "id": 1,
    "name": "first_name",
    "label": "First Name",
    "field_type": "text",
    "options": null
  }]
}
```

It returns a dictionary of candidate answers keyed by field `id` (if present) otherwise by `name`/`label`. 