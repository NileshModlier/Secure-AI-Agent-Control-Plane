
from pathlib import Path
BASE = Path('/app/config')

def read_file(path: str):
    p = Path(path).resolve()
    if not str(p).startswith(str(BASE)):
        raise PermissionError('Out of bounds')
    return p.read_text()
