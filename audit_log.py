
import json, logging, uuid
from datetime import datetime

logger = logging.getLogger('audit')
logger.setLevel(logging.INFO)
handler = logging.FileHandler('audit.log')
handler.setFormatter(logging.Formatter('%(message)s'))
logger.addHandler(handler)

def emit_audit_event(**kwargs):
    event = {'audit_id': str(uuid.uuid4()), 'timestamp': datetime.utcnow().isoformat(), **kwargs}
    logger.info(json.dumps(event))
