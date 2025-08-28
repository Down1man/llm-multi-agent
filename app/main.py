from fastapi import FastAPI
from pydantic import BaseModel
import os
from app.orchestrator import Orchestrator

app = FastAPI(title="LLM Multi-Agent Demo")

class TaskRequest(BaseModel):
    query: str

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock")

@app.post("/run_task")
async def run_task(req: TaskRequest):
    orch = Orchestrator(provider=LLM_PROVIDER)
    result = await orch.run(req.query)
    return result
