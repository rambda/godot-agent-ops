# Session

### `gd __local__.session_list`

List every running Godot editor with the Agent Tools plugin enabled (each becomes a separate 'session' the shim can target). Each entry: {pid, port, project_path, project_name, godot_version, started_at_unix, active}. The shim's default target is the most-recently-started session; use session_activate to pin a specific one.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd __local__.session_list
```

### `gd __local__.session_activate`

Pin subsequent tool calls to a specific Godot editor session (by pid from session_list). Pass pid:null to clear the pin and fall back to 'most-recently-started'. Changing the active session tears down the existing TCP connection; the next call reconnects to the new target.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "pid": {
      "type": [
        "integer",
        "null"
      ],
      "description": "PID of the session to target; null to clear."
    }
  }
}
```

**Example:**

```bash
cli/gd __local__.session_activate
```

