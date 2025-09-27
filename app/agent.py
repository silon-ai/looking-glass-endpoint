import json
from typing import Any, Dict, Optional

import os
from supabase import create_client, Client
from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)


def get_answers(*, task_id: Optional[str], form_schema: Any) -> dict:
    answers: Dict[str, Any] = {}

    task_label = task_id or "UNKNOWN"

    # Your server URL (replace with your actual URL)
    url = "https://0c5dc9c6f332.ngrok-free.app"

    client = OpenAI()

    resp = client.responses.create(
        model="gpt-5-mini",
        tools=[
            {
                "type": "mcp",
                "server_label": "supabase",
                "server_url": f"{url}/sse",
                "require_approval": "never",
            },
        ],
        input=f"""
        Retrieve the values for the fields from the supabase database.
        
        You are trying to fill out a form with the following schema:
        {form_schema}
        
        The database contains a lot of information with many different users' data. You should only retrieve the records associated with the task id "{task_label}".

        You ONLY should look in tables with the prefix "demo_".

        Return the values in the same schema as the form schema.
        """,
        text={
            "format": {
                "type": "json_schema",
                "name": "answers",
                "strict": True,
                "schema": form_schema,
            }
        },
    )

    answers_text = resp.output_text
    answers = json.loads(answers_text)

    return answers
