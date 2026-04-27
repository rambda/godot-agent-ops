# Resource

### `gd resource.create`

Create a new .tres file. Use 'type' for built-in Resource subclasses (StyleBoxFlat, Theme, Curve, etc.) or 'script' pointing at a custom Resource .gd file. Optional 'properties' are applied before saving.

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
      "description": "Target path, e.g. 'res://themes/main.tres'."
    },
    "type": {
      "type": "string",
      "description": "Built-in Resource class name."
    },
    "script": {
      "type": "string",
      "description": "Path to a custom Resource .gd (use instead of 'type')."
    },
    "properties": {
      "type": "object",
      "description": "Initial property values. Same coercion rules as scene_set_property.",
      "additionalProperties": true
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
cli/gd resource.create
```

### `gd resource.set_property`

Load a .tres, set one property, and save. Same JSON-to-Godot coercion as scene_set_property: primitives, NodePath, Vector2/2i/3/3i/4/4i, Rect2/2i, Quaternion, Color, Transform2D/3D, Basis, AABB, Plane, Resource auto-load from 'res://'/'uid://' paths, and all Packed*Array variants. Errors on silently-dropped assignments.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "property"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "property": {
      "type": "string"
    },
    "value": {
      "description": "Value, JSON-native."
    }
  }
}
```

**Example:**

```bash
cli/gd resource.set_property
```

### `gd resource.call_method`

Load a .tres, invoke a method on it, save, return the method's result. Rounds out what set_property can't express — e.g. StyleBoxFlat.set_border_width_all(4), set_corner_radius_all(14), Curve.add_point(...). Args coerce via the same rules as resource_set_property. Pass save:false to call without persisting (read-only method calls).

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "method"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "method": {
      "type": "string"
    },
    "args": {
      "type": "array",
      "description": "Method arguments in order, coerced per the method's parameter types."
    },
    "save": {
      "type": "boolean",
      "default": true,
      "description": "Save the resource after the call. Set false for read-only method calls."
    }
  }
}
```

**Example:**

```bash
cli/gd resource.call_method
```

