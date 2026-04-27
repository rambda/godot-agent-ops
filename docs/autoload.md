# Autoload

### `gd autoload.add`

Register an autoload. Singleton by default (adds the '*' prefix so the name is globally accessible).

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "name",
    "path"
  ],
  "properties": {
    "name": {
      "type": "string",
      "description": "Globally-accessible name, e.g. 'GameState'."
    },
    "path": {
      "type": "string",
      "description": "Path to a .gd or .tscn, e.g. 'res://autoload/game_state.gd'."
    },
    "singleton": {
      "type": "boolean",
      "default": true
    }
  }
}
```

**Example:**

```bash
cli/gd autoload.add
```

### `gd autoload.remove`

Unregister an autoload by name.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "name"
  ],
  "properties": {
    "name": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd autoload.remove
```

### `gd autoload.list`

List all registered autoloads with their paths and singleton flags.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd autoload.list
```

