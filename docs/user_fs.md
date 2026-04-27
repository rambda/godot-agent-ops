# User Fs

### `gd user_fs.read`

Read a text file from the user:// data directory — where games persist save files, custom-level JSON, settings, etc. Separate from fs_list (which is res://-only) because user:// is runtime-written state.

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
      "description": "Must begin with 'user://'."
    }
  }
}
```

**Example:**

```bash
cli/gd user_fs.read
```

### `gd user_fs.list`

List files and subdirectories under a user:// directory. Optionally recursive.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "dir": {
      "type": "string",
      "default": "user://",
      "description": "Must begin with 'user://'."
    },
    "recursive": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd user_fs.list
```

