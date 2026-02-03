from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Entropy API", version="0.1.0")

class ProjectConfig(BaseModel):
    version: str
    project: str
    targets: dict
    agents: List[dict]
    scenarios: List[dict]

@app.get("/")
def health_check():
    return {"status": "ok", "service": "Entropy Orchestrator"}

@app.post("/runs")
async def trigger_run(config: ProjectConfig):
    """
    Receives an entropy.yaml configuration and schedules a Temporal workflow.
    """
    try:
        # Lazy connect for MVP
        from temporalio.client import Client
        client = await Client.connect("localhost:7233")

        handle = await client.start_workflow(
            "EntropyRunWorkflow",
            args=[config.model_dump()],
            id=f"run-{config.project}-{config.version}",
            task_queue="entropy-task-queue",
        )

        return {"run_id": handle.id, "status": "scheduled"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/runs/{run_id}")
def get_run_status(run_id: str):
    return {"run_id": run_id, "status": "running", "completed_scenarios": 2, "failed_scenarios": 0}