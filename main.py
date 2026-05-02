
from fastapi import FastAPI
from app.api import agent, admin

app = FastAPI(
    title="AI Agent Control Plane",
    description="Policy-governed execution environment for autonomous AI agents",
    version="1.0.0"
)

app.include_router(agent.router, prefix="/agent", tags=["Agent"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])

@app.get("/health")
def health():
    return {"status": "healthy"}
