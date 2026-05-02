
from app.tools.filesystem import read_file
from app.tools.http import http_get

TOOL_REGISTRY = {
    'filesystem.read': read_file,
    'http.get': http_get
}
