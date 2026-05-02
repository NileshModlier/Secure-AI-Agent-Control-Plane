
from fastapi import APIRouter
from app.core.session_store import STATE
from app.security.identity import issue_agent_token

router = APIRouter()

@router.post('/kill')
def kill():
    STATE.kill_switch_enabled = True
    return {'status': 'kill-switch enabled'}

@router.post('/restore')
def restore():
    STATE.kill_switch_enabled = False
    return {'status': 'execution restored'}

@router.post('/issue-agent-token')
def issue(agent_id: str):
    return {'token': issue_agent_token(agent_id)}
