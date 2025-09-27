from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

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
    form_id: int
    task_id: Optional[str] = None
    form_schema: Any


class StartPayload(BaseModel):
    task_id: str
    session_id: str


MOCK_SUPPLEMENTAL: Dict[str, Dict[str, str]] = {
    "TASK-12345": {
        "Name": "Alex Rivera",
        "Phone number": "(415) 555-0130",
        "Member ID": "LG-00987",
        "Date of Birth": "1991-04-15",
        "University": "Harvard University",
    }
}


def get_supplemental_info(task_id: str) -> Dict[str, str]:
    default = {
        "Task": task_id,
        "Notes": "No supplemental information stored for this task.",
    }
    return MOCK_SUPPLEMENTAL.get(task_id, default)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/")
def respond(payload: ForwardPayload) -> Dict[str, Any]:
    answers = get_answers(task_id=payload.task_id, form_schema=payload.form_schema)
    return answers


@app.post("/start")
def start(payload: StartPayload) -> Dict[str, Any]:
    supplemental = get_supplemental_info(payload.task_id)
    return {
        "task_id": payload.task_id,
        "session_id": payload.session_id,
        "supplemental_information": supplemental,
    }
