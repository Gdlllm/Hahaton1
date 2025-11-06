import os, datetime as dt
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from sqlalchemy import insert
from .db import SessionLocal, engine
from .models import Base, Complaint, LlmResult
from .aggregates import router as agg_router

# Используем только Ollama
from .llm_ollama import analyze

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(agg_router)
templates = Jinja2Templates(directory="templates")

class ComplaintIn(BaseModel):
    received_at: str | None = None
    text: str

@app.post("/api/complaint")
def submit(payload: ComplaintIn):
    received_at = payload.received_at or (dt.datetime.utcnow().isoformat() + "Z")
    with SessionLocal() as s:
        cid = s.execute(
            insert(Complaint).values(received_at=received_at, text=payload.text).returning(Complaint.id)
        ).scalar_one()
        res = analyze(received_at, payload.text)
        rec = {
            "complaint_id": cid,
            "language": res.get("language","mixed"),
            "priority": res.get("priority","medium"),
            "tuple_object": res.get("tuple",{}).get("object"),
            "tuple_time": res.get("tuple",{}).get("time"),
            "tuple_place": res.get("tuple",{}).get("place"),
            "tuple_aspect": res.get("tuple",{}).get("aspect"),
            "recommendation_kk": res.get("recommendation_kk",""),
            "raw_json": res
        }
        s.execute(insert(LlmResult).values(**rec))
        s.commit()
    return {"ok": True, "complaint_id": cid, "result": res}

@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/healthz")
def healthz():
    return {"ok": True}
