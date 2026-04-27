# Signal

### `gd signal.connect`

Connect a signal between two nodes in the currently-edited scene. Connection is persistent (serialized into the .tscn as a [connection] block). Validates signal name, method existence, and arity.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "from",
    "signal",
    "to",
    "method"
  ],
  "properties": {
    "from": {
      "type": "string",
      "description": "Source node path."
    },
    "signal": {
      "type": "string"
    },
    "to": {
      "type": "string",
      "description": "Target node path."
    },
    "method": {
      "type": "string",
      "description": "Method name on the target's script."
    }
  }
}
```

**Example:**

```bash
cli/gd signal.connect
```

### `gd signal.disconnect`

Disconnect a specific signal wiring from the currently-edited scene.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "from",
    "signal",
    "to",
    "method"
  ],
  "properties": {
    "from": {
      "type": "string"
    },
    "signal": {
      "type": "string"
    },
    "to": {
      "type": "string"
    },
    "method": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd signal.disconnect
```

### `gd signal.list`

List outgoing signal connections on a node. Each entry includes flags and a 'persistent' boolean so you can filter editor-serialized connections from runtime ones.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "persistent_only": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd signal.list
```

