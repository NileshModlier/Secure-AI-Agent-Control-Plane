
from fastapi import APIRouter, HTTPException, Depends
from uuid import uuid4
from app.models.schemas import AgentRequest, AgentResponse
from app.core.session_store import STATE
from app.core.policy_client import evaluate_policy
from app.security.identity import verify_agent_token
from app.tools.registry import TOOL_REGISTRY
from app.observability.audit_log import emit_audit_event
from app.observability.anomalies import detect_anomalies

router = APIRouter()

@router.post('/execute', response_model=AgentResponse)
def execute(request: AgentRequest, identity: dict = Depends(verify_agent_token)):
    request_id = str(uuid4())
    agent_id = identity['sub']

    if STATE.kill_switch_enabled:
        emit_audit_event(agent_id=agent_id, intent=request.intent,
                         requested_tool=request.requested_tool,
                         decision='DENY', reason='Kill switch enabled',
                         execution_status='BLOCKED', context=request.context,
                         request_id=request_id)
        raise HTTPException(status_code=403, detail='Execution disabled')

    if request.agent_id != agent_id:
        raise HTTPException(status_code=403, detail='Identity mismatch')

    allowed = evaluate_policy({
        'agent_id': agent_id,
        'intent': request.intent,
        'requested_tool': request.requested_tool,
        'context': request.context
    })

    if not allowed:
        emit_audit_event(agent_id=agent_id, intent=request.intent,
                         requested_tool=request.requested_tool,
                         decision='DENY', reason='Policy denied',
                         execution_status='NOT_EXECUTED', context=request.context,
                         request_id=request_id)
        return AgentResponse(decision='DENY', reason='Policy denied', request_id=request_id)

    anomalies = detect_anomalies(agent_id, request.requested_tool, request.intent)

    tool = TOOL_REGISTRY.get(request.requested_tool)
    if not tool:
        raise HTTPException(status_code=400, detail='Tool not registered')

    try:
        tool(**request.context)
        emit_audit_event(agent_id=agent_id, intent=request.intent,
                         requested_tool=request.requested_tool,
                         decision='ALLOW', reason='Executed',
                         execution_status='SUCCESS', context={'anomalies': anomalies, **request.context},
                         request_id=request_id)
        return AgentResponse(decision='ALLOW', reason='Executed', request_id=request_id)
    except Exception as e:
        emit_audit_event(agent_id=agent_id, intent=request.intent,
                         requested_tool=request.requested_tool,
                         decision='ERROR', reason=str(e),
                         execution_status='FAILED', context=request.context,
                         request_id=request_id)
        return AgentResponse(decision='ERROR', reason=str(e), request_id=request_id)
