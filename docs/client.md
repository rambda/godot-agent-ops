# Client

### `gd client.list`

List supported MCP clients and whether each has the godot-agent-tools server configured. Shows the config file path for every client so users know where to look.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd client.list
```

### `gd client.configure`

Write the godot-agent-tools MCP server entry into the specified client's config file. Idempotent (won't duplicate); pass overwrite:true to force-replace an existing entry. Supported clients: claude_code_project, claude_code_user, claude_desktop, cursor_project, cursor_user.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "client"
  ],
  "properties": {
    "client": {
      "type": "string",
      "enum": [
        "claude_code_project",
        "claude_code_user",
        "claude_desktop",
        "cursor_project",
        "cursor_user"
      ]
    },
    "overwrite": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd client.configure
```

### `gd client.remove`

Remove the godot-agent-tools entry from the specified client's config.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "client"
  ],
  "properties": {
    "client": {
      "type": "string",
      "enum": [
        "claude_code_project",
        "claude_code_user",
        "claude_desktop",
        "cursor_project",
        "cursor_user"
      ]
    }
  }
}
```

**Example:**

```bash
cli/gd client.remove
```

