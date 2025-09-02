from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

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
    fields: List[FieldIn]


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/")
def respond(payload: ForwardPayload) -> Dict[str, Any]:
    answers: Dict[str, Any] = {}

    for f in payload.fields:
        key: str = str(f.id) if f.id is not None else (f.name or f.label or "unknown")
        ftype = (f.field_type or "text").lower()

        value: Any = None
        if f.options and len(f.options) > 0:
            # choose the first option's value, fallback to label
            first = f.options[0]
            opt_val = first.get("value") or first.get("label")
            if ftype == "checkbox":
                value = [opt_val]
            else:
                value = opt_val
        elif ftype in {"radio", "checkbox", "select"}:
            value = None
        else:
            base = f.name or f.label or "field"
            value = f"demo-{base}"

        answers[key] = value

    return answers 