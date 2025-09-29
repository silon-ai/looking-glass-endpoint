from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client, Client

from app.agent import get_answers

app = FastAPI(title="Looking Glass Demo Backend", version="0.1.0")


class FieldIn(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    label: Optional[str] = None
    description: Optional[str] = None
    field_type: Optional[str] = None
    options: Optional[List[Dict[str, Optional[str]]]] = None


class ForwardPayload(BaseModel):
    page_id: int
    task_id: Optional[str] = None
    form_schema: Any


class StartPayload(BaseModel):
    task_id: str
    session_id: str


def get_supplemental_info(task_id: str) -> Dict[str, str]:
    supabase: Client = create_client(
        os.getenv("SUPABASE_URL"),
        os.getenv("SUPABASE_KEY"),
    )
    default = {
        "Task": task_id,
        "Notes": "No supplemental information stored for this task.",
    }
    
    results = supabase.table("demo_provider_info").select("*").eq("task_id", task_id).execute()
    if results.data:
        return results.data[0]
    return default


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/")
def respond(payload: ForwardPayload) -> Dict[str, Any]:
    # retrieve previous context from session

    # pass session context to LLM 
    answers = get_answers(task_id=payload.task_id, form_schema=payload.form_schema)

    # store the request w/session id
    return answers

def get_task_eval_labels(task_id: str) -> List[str]:
    # just set default ones for now
    return ["healthfirst"]

@app.post("/start")
def start(payload: StartPayload) -> Dict[str, Any]:
    supplemental = get_supplemental_info(payload.task_id)

    # get which task eval labels should apply given the task id
    task_eval_labels = get_task_eval_labels(payload.task_id)
    return {
        "task_id": payload.task_id,
        "session_id": payload.session_id,
        "supplemental_information": supplemental,
        "task_labels": task_eval_labels,
    }
