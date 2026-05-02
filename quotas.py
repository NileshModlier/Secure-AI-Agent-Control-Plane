
from collections import defaultdict
import time

WINDOW = 3600  # 1 hour
MAX_EXECUTIONS = 100

executions = defaultdict(list)

def check_quota(agent_id: str):
    now = time.time()
    executions[agent_id] = [t for t in executions[agent_id] if now - t < WINDOW]
    if len(executions[agent_id]) >= MAX_EXECUTIONS:
        return False
    executions[agent_id].append(now)
    return True
