# Refs

### `gd refs.validate_project`

Project-wide scan for broken references: unparseable scripts, missing ext_resources, dangling UIDs, signal connections pointing at missing nodes or methods.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd refs.validate_project
```

### `gd refs.find_usages`

Find every file referencing a resource. Accepts a path or a uid:// — searches for both forms so uid-indirected references are caught. Returns file path, line number, and matched text.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "target"
  ],
  "properties": {
    "target": {
      "type": "string",
      "description": "'res://...' or 'uid://...'"
    }
  }
}
```

**Example:**

```bash
cli/gd refs.find_usages
```

### `gd refs.rename`

Move a file and rewrite every path-form reference to it. The .uid and .import sidecars are moved too so UID-form references keep resolving. Supports dry_run to preview changes without touching disk.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "from",
    "to"
  ],
  "properties": {
    "from": {
      "type": "string"
    },
    "to": {
      "type": "string"
    },
    "overwrite": {
      "type": "boolean",
      "default": false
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
cli/gd refs.rename
```

### `gd refs.rename_class`

Rename 'class_name X' to 'class_name Y' across the project — updates the defining script and every word-boundary reference in .gd / .tscn / .tres files. Best-effort (won't distinguish an X that happens to be a local variable); use dry_run first.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "from",
    "to"
  ],
  "properties": {
    "from": {
      "type": "string"
    },
    "to": {
      "type": "string"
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
cli/gd refs.rename_class
```

