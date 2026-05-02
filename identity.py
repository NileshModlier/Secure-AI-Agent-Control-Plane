
from datetime import datetime, timedelta
import jwt
from fastapi import Header, HTTPException

SECRET = 'CHANGE_ME'
ALG = 'HS256'
ISSUER = 'ai-agent-control-plane'
TTL = 15

def issue_agent_token(agent_id: str):
    now = datetime.utcnow()
    return jwt.encode({
        'sub': agent_id,
        'iss': ISSUER,
        'iat': now,
        'exp': now + timedelta(minutes=TTL)
    }, SECRET, algorithm=ALG)

def verify_agent_token(authorization: str = Header(...)):
    if not authorization.startswith('Bearer '):
        raise HTTPException(401, 'Invalid auth')
    token = authorization.replace('Bearer ', '')
    try:
        return jwt.decode(token, SECRET, algorithms=[ALG], issuer=ISSUER)
    except Exception:
        raise HTTPException(401, 'Invalid token')
