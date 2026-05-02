
from pydantic import BaseModel
from typing import Dict
from datetime import datetime

class AgentRequest(BaseModel):
    agent_id: str
    intent: str
    requested_tool: str
    context: Dict[str, str]
    timestamp: datetime

class AgentResponse(BaseModel):
    decision: str
    reason: str
    request_id: str
