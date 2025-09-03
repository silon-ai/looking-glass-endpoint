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
    backend_selector: Dict[str, Any] = {}
    form_schema: Any


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/")
def respond(payload: ForwardPayload) -> Dict[str, Any]:
    answers = get_answers(
        backend_selector=payload.backend_selector, form_schema=payload.form_schema
    )
    print(answers)

    return answers
