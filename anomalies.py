
from collections import defaultdict
import time
HISTORY = defaultdict(list)
WINDOW = 60
MAX_CALLS = 5

def detect_anomalies(agent_id, tool, intent):
    now = time.time()
    HISTORY[agent_id] = [(t, x) for t, x in HISTORY[agent_id] if now - t < WINDOW]
    HISTORY[agent_id].append((now, tool))
    anomalies = []
    if len(HISTORY[agent_id]) > MAX_CALLS:
        anomalies.append('TOOL_SPAM')
    if 'read' not in intent.lower() and 'filesystem' in tool:
        anomalies.append('INTENT_MISMATCH')
    return anomalies
