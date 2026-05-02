
package agent.tools

default allow = false

allow {
  input.requested_tool == "filesystem.read"
  startswith(input.context.path, "/app/config")
}

allow {
  input.requested_tool == "http.get"
}
