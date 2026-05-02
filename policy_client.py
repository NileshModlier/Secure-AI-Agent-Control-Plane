
import requests
OPA_URL = 'http://opa:8181/v1/data/agent/tools/allow'

def evaluate_policy(input_data: dict) -> bool:
    r = requests.post(OPA_URL, json={'input': input_data}, timeout=2)
    r.raise_for_status()
    return bool(r.json().get('result'))
