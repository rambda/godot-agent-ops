# Project

### `gd project.get_setting`

Read a project.godot setting by key (e.g. 'application/config/name'). Returns {exists: false} if unset.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "key"
  ],
  "properties": {
    "key": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd project.get_setting
```

### `gd project.set_setting`

Write a project.godot setting and save. DESTRUCTIVE — mutates project.godot. Prefer specific tools (autoload_add, etc.) when available.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "key",
    "value"
  ],
  "properties": {
    "key": {
      "type": "string"
    },
    "value": {
      "description": "JSON-native value."
    }
  }
}
```

**Example:**

```bash
cli/gd project.set_setting
```

