# Fs

### `gd fs.read_text`

Read a text file under res://. Complement to user_fs_read (which targets user:// for runtime-written state).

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
      "description": "Must begin with 'res://'."
    }
  }
}
```

**Example:**

```bash
cli/gd fs.read_text
```

### `gd fs.write_text`

Write a text file under res://. Creates parent directories if needed; triggers the editor's filesystem rescan so the new file shows up in the FileSystem dock immediately. For .gd scripts prefer script_create / script_patch — those run a parse check.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "content"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "content": {
      "type": "string"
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
cli/gd fs.write_text
```

### `gd fs.list`

Enumerate project files by type with optional glob filter. Types: all | scene | script | resource | shader | image | audio. Skips the agent_tools addon by default.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "type": {
      "type": "string",
      "enum": [
        "all",
        "scene",
        "script",
        "resource",
        "shader",
        "image",
        "audio"
      ],
      "default": "all"
    },
    "glob": {
      "type": "string",
      "description": "Optional case-insensitive glob, e.g. 'res://scenes/**/*.tscn'."
    },
    "include_addons": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd fs.list
```

