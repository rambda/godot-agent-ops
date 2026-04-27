# Logs

### `gd logs.read`

Read print / push_error / push_warning output from the currently running game (captured by the _MCPGameBridge autoload). Entries include level, message, and timestamp. Returns an empty buffer with a helpful note if the game isn't running.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "clear": {
      "type": "boolean",
      "default": false,
      "description": "Clear the buffer after reading."
    },
    "max_lines": {
      "type": "integer",
      "default": 200,
      "description": "Cap on entries returned; older entries are omitted first."
    }
  }
}
```

**Example:**

```bash
cli/gd logs.read
```

### `gd logs.clear`

Drop the game log buffer. Safe to call whether the game is running or not.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd logs.clear
```

