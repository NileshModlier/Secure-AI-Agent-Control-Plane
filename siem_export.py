
import json
from app.observability.audit_log import emit_audit_event
import logging

siem_logger = logging.getLogger('siem')
siem_logger.setLevel(logging.INFO)
handler = logging.FileHandler('siem.log')
handler.setFormatter(logging.Formatter('%(message)s'))
siem_logger.addHandler(handler)

def export_to_siem(event: dict):
    siem_logger.info(json.dumps(event))
