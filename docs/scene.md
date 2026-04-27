# Scene

### `gd scene.inspect`

Return the node tree of a scene as JSON (name, class, node_path, script, children). Omit 'path' to inspect the currently-edited scene. Read-only.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "path": {
      "type": "string",
      "description": "Scene resource path (e.g. 'res://Main.tscn'). If omitted, uses the currently-edited scene."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.inspect
```

### `gd scene.new`

Create a new .tscn file from scratch with a root node of the given type. Opens the scene in the editor by default so subsequent scene.* calls target it.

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
      "description": "'res://...' ending in .tscn"
    },
    "root_type": {
      "type": "string",
      "default": "Node",
      "description": "Godot class name for the root node."
    },
    "root_name": {
      "type": "string",
      "description": "Root node name; defaults to the class name."
    },
    "overwrite": {
      "type": "boolean",
      "default": false
    },
    "open_after": {
      "type": "boolean",
      "default": true
    }
  }
}
```

**Example:**

```bash
cli/gd scene.new
```

### `gd scene.instance_packed`

Add an existing .tscn as a sub-scene child of a node in the currently-edited scene. Refuses to instance a scene into itself.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "scene_path"
  ],
  "properties": {
    "scene_path": {
      "type": "string",
      "description": "Path to the .tscn to instance."
    },
    "parent_path": {
      "type": "string",
      "description": "Parent NodePath; '.' for root. Defaults to '.'.",
      "default": "."
    },
    "name": {
      "type": "string",
      "description": "Instance node name; defaults to the scene's root name."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.instance_packed
```

### `gd scene.add_node`

Add a new node to the currently-edited scene. Sets owner so the node persists on save.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "type"
  ],
  "properties": {
    "type": {
      "type": "string",
      "description": "Godot class name, e.g. 'Node2D', 'Sprite2D', 'Label'."
    },
    "name": {
      "type": "string",
      "description": "Node name; defaults to the class name."
    },
    "parent_path": {
      "type": "string",
      "description": "NodePath of parent relative to scene root. '.' means root. Defaults to '.'."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.add_node
```

### `gd scene.remove_node`

Remove a node (and its descendants) from the currently-edited scene. Cannot remove the root.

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
    }
  }
}
```

**Example:**

```bash
cli/gd scene.remove_node
```

### `gd scene.duplicate_node`

Clone a node (with descendants) in the currently-edited scene. Owner is set recursively so the duplicated subtree serializes. Defaults to adding under the source's parent; override with parent_path.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path"
  ],
  "properties": {
    "node_path": {
      "type": "string",
      "description": "Source node to clone."
    },
    "new_name": {
      "type": "string",
      "description": "Name for the copy; defaults to auto-generated '<name>2' style."
    },
    "parent_path": {
      "type": "string",
      "description": "Destination parent; defaults to the source's parent."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.duplicate_node
```

### `gd scene.reparent`

Move a node under a new parent in the currently-edited scene. Preserves global transform by default; refuses cycles.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "new_parent_path"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "new_parent_path": {
      "type": "string"
    },
    "keep_global_transform": {
      "type": "boolean",
      "default": true
    }
  }
}
```

**Example:**

```bash
cli/gd scene.reparent
```

### `gd scene.set_property`

Set a property on a node. JSON-to-Godot coercion: primitives (bool/int/float/String/StringName) pass through; NodePath from a string; Vector2/2i/3/3i/4/4i from [x, y(, z(, w))]; Rect2/2i from [x, y, width, height]; Quaternion from [x, y, z, w]; Color from [r, g, b(, a)] or '#rrggbb(aa)'; Transform2D from {origin: [x,y], rotation: radians, scale: [x,y], skew?}; Transform3D from {origin: [x,y,z], rotation: [x,y,z] (euler rad), scale: [x,y,z]}; Basis from {rotation, scale} (same shape as Transform3D minus origin); AABB from {position: [x,y,z], size: [x,y,z]}; Plane from {normal: [x,y,z], d: float}; Resource-typed properties (e.g. a CollisionShape2D's 'shape') auto-load from 'res://...' or 'uid://...' path strings; Packed{String,Int32,Int64,Float32,Float64,Vector2,Vector3,Color}Array from plain JSON arrays (element-wise coerced); other types pass through as-is. Returns an error if Godot drops the assignment (e.g. type mismatch) instead of echoing a misleading null.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "property"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "property": {
      "type": "string"
    },
    "value": {
      "description": "Value, JSON-native. See description for coercion rules."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.set_property
```

### `gd scene.get_property`

Read a property from a node in the currently-edited scene. Mirror of scene_set_property — useful for 'what's the current value?' queries without dumping the whole tree.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "property"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "property": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd scene.get_property
```

### `gd scene.build_tree`

Build a subtree in the currently-edited scene in one call — recursive spec instead of dozens of scene_add_node + scene_set_property + script_attach round trips. Each tree entry: {type: 'ClassName' (required), name?: string, properties?: {propname: value, ...}, script?: 'res://...', children?: [entry, ...]}. Properties are coerced via the same rules as scene_set_property (Vectors from arrays, Resources auto-loaded from res:// paths, Transforms from {origin,rotation,scale}, etc.). Script is attached before properties so script-exported vars are settable in the same call. Atomic: if any entry fails (unknown type, missing property, coercion error, read-only slot, silent-null assignment), every node created during this call is rolled back — the scene is left in its pre-call state.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "nodes"
  ],
  "properties": {
    "parent_path": {
      "type": "string",
      "default": ".",
      "description": "Where to attach the new subtree. '.' = scene root."
    },
    "nodes": {
      "type": "array",
      "description": "Top-level tree entries (each may have arbitrarily nested children).",
      "items": {
        "type": "object",
        "required": [
          "type"
        ],
        "properties": {
          "type": {
            "type": "string",
            "description": "Godot class name (e.g. 'PanelContainer', 'Button')."
          },
          "name": {
            "type": "string"
          },
          "script": {
            "type": "string",
            "description": "Path to a .gd to attach before properties are applied."
          },
          "properties": {
            "type": "object",
            "additionalProperties": true,
            "description": "Property → value pairs; values use the scene_set_property coercion rules."
          },
          "children": {
            "type": "array",
            "description": "Nested entries using the same shape as this one."
          }
        }
      }
    }
  }
}
```

**Example:**

```bash
cli/gd scene.build_tree
```

### `gd scene.call_method`

Invoke a method on a node in the currently-edited scene (e.g. a custom helper, or Godot built-ins like 'queue_free', 'add_to_group'). Args are coerced against the method's declared parameter types using the same rules as scene_set_property — including 'res://...' → Resource auto-load. Return value is JSON-native. Useful when properties alone can't express what you need — e.g. calling a script method with multiple args.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "method"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "method": {
      "type": "string"
    },
    "args": {
      "type": "array",
      "description": "Method arguments in order. Each is coerced based on the method's declared parameter type."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.call_method
```

### `gd scene.open`

Open a scene in the editor so subsequent scene.* calls target it.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path"
  ],
  "properties": {
    "path": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd scene.open
```

### `gd scene.save`

Save the currently-edited scene. Pass 'path' to save-as (rebinds the scene to that path). REQUIRED for fresh scenes: if the scene has never been saved (no backing file), the tool returns an error rather than triggering Godot's native Save-As dialog (which would block the editor waiting for a human click). Always pass 'path' when you built the scene from scratch via scene.build_tree / scene.add_node without going through scene.new.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "path": {
      "type": "string",
      "description": "Save-as target, required when the scene has no existing file."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.save
```

### `gd scene.current`

Describe the currently-edited scene, or return {open: false} if none is open.

**Parameters:**

_No parameters._

**Example:**

```bash
cli/gd scene.current
```

### `gd scene.capture_screenshot`

Save a PNG of the editor viewport for the open scene (2D or 3D selected automatically). Clean capture — no editor grid/gizmos. Empty scenes render as the viewport background color. Default output: res://.godot/agent_tools/<scene-name>.png.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "output": {
      "type": "string",
      "description": "Optional output path (res://...). Defaults to res://.godot/agent_tools/<scene>.png."
    }
  }
}
```

**Example:**

```bash
cli/gd scene.capture_screenshot
```

