# Docs

### `gd docs.class_ref`

Return the public API of a Godot class (methods, properties, signals, constants) so the agent can plan calls without guessing. Defaults to class-local members; pass include_inherited:true to include ancestors.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "class_name"
  ],
  "properties": {
    "class_name": {
      "type": "string",
      "description": "Godot class name, e.g. 'Timer', 'AnimationPlayer'."
    },
    "include_inherited": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd docs.class_ref
```

