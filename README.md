# Looking Glass Demo Backend

A minimal FastAPI server that accepts forwarded form requests and returns candidate answers.
This is what the engineer needs to setup to start using looking-glass.

Here, we have a minimal example that connects an MCP server to a Postgres database with our data entities.
1. LookingGlass forwards a form request to the demo server, containing the form schema and the task identifier.
1. The FastAPI server kicks off an agent request, specifying the response schema as the form field schema, and adding the MCP server as a tool.
1. The MCP serves requests from the LLM to the Postgres database (behind ngrok/reverse proxy).
1. The agent responds to LookingGlass with the candidate answers. 
1. LookingGlass forwards them back to the extension.

## Run

```bash
cd demo
uv run uvicorn app.main:app --reload --port 8020 --host 0.0.0.0
uv run postgres-mcp "<POSTGRES_CONNECTION_STRING>" --sse-port 8021 --transport sse --access-mode restricted
docker run -p 8021:8000 \
  -e DATABASE_URI=postgresql://postgres.xloqhvkhmxavvdssxtqr:an9R4ALlcf2w6eoY@aws-1-us-east-2.pooler.supabase.com:6543/postgres \
  crystaldba/postgres-mcp --access-mode=unrestricted --transport=sse
```

Health check: `GET http://localhost:8020/health`

## Connect the main backend

Set the backend to forward to this demo server by exporting:

```bash
export CLIENT_BACKEND_URL="http://localhost:8020/"
export CLIENT_START_URL="http://localhost:8020/start"
```

Then create a filing from the main backend; it will POST the form payload here and store the returned candidate answers.

## Response shape

### Candidate answers

The endpoint `POST /` accepts:

```json
{
  "page_id": 1,
  "task_id": "TASK-12345",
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

### Supplemental information

The endpoint `POST /start` accepts:

```json
{
  "task_id": "TASK-12345",
  "session_id": "SESSION-0001"
}
```

It returns JSON with a `supplemental_information` object keyed by human-friendly labels, and a `task_labels` array to tag the task for evaluations and filtering.

Example response:

```json
{
  "session_id": "SESSION-0001",
  "supplemental_information": {
    "Customer": "Jane Doe",
    "DOB": "1990-04-12"
  },
  "task_labels": ["priority:high", "product:loans"]
}
```
