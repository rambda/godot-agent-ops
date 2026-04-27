# Script

### `gd script.patch`

Apply targeted edits to an existing .gd file. Two modes: 'replacements' is an array of {old, new} where each 'old' must match exactly once in the file (ambiguous or missing matches return a clean error instead of silently mangling); 'full_source' overwrites the whole file. After writing, the tool parse-checks the result via ResourceLoader.load; if parsing fails the original is restored and an error is returned. Supports dry_run.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path"
  ],
  "properties": {
    "path": {
      "type": "string",
      "description": "Target .gd file."
    },
    "replacements": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "old",
          "new"
        ],
        "properties": {
          "old": {
            "type": "string"
          },
          "new": {
            "type": "string"
          }
        }
      }
    },
    "full_source": {
      "type": "string",
      "description": "Alternative to replacements: overwrite with this full source."
    },
    "dry_run": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd script.patch
```

### `gd script.create`

Create a new .gd file with 'extends' and optional 'class_name', and optionally attach it to a node in the currently-edited scene.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path"
  ],
  "properties": {
    "path": {
      "type": "string",
      "description": "Target path, e.g. 'res://scripts/Player.gd'."
    },
    "extends": {
      "type": "string",
      "default": "Node"
    },
    "class_name": {
      "type": "string"
    },
    "attach_to_node": {
      "type": "string",
      "description": "NodePath in the currently-edited scene."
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
cli/gd script.create
```

### `gd script.attach`

Attach an existing script to a node in the currently-edited scene.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "script_path"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "script_path": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd script.attach
```

