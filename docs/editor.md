# Editor

### `gd editor.state`

Consolidated editor + project status in one call: Godot version, project name, current scene (path/class/root_name/open), list of open scenes, is-playing flag, playing scene path.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd editor.state
```

### `gd editor.selection_get`

Return the currently-selected nodes in the editor tree dock — for 'operate on what I clicked' workflows.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd editor.selection_get
```

### `gd editor.selection_set`

Select specific nodes in the editor tree dock. Useful after an agent operation to point the user's attention at the result.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_paths"
  ],
  "properties": {
    "node_paths": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "NodePaths relative to the scene root. '.' = root."
    }
  }
}
```

**Example:**

```bash
cli/gd editor.selection_set
```

### `gd editor.game_screenshot`

Capture the viewport of the CURRENTLY RUNNING game (after user pressed F5 etc.). Works via the _MCPGameBridge autoload registered by this plugin. If no game is running, returns an error pointing the user to run.scene_headless as the subprocess-based alternative.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "output": {
      "type": "string",
      "default": "res://.godot/agent_tools/game_screenshot.png"
    },
    "timeout_ms": {
      "type": "integer",
      "default": 5000
    }
  }
}
```

**Example:**

```bash
cli/gd editor.game_screenshot
```

### `gd editor.reload_filesystem`

Trigger an editor filesystem rescan. Call this after creating/moving/deleting files via tools that bypass the editor, so load() and the FileSystem dock see the changes.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd editor.reload_filesystem
```

### `gd editor.save_all_scenes`

Save every currently-open scene in the editor.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd editor.save_all_scenes
```

