# Physics

### `gd physics.autofit_collision_shape_2d`

Compute a CollisionShape2D sized to a sibling Sprite2D/AnimatedSprite2D's visual bounds. Can auto-create the CollisionShape2D if it doesn't exist yet (pass create:true). Shape type: 'rectangle' (default), 'circle', or 'capsule'. Optional margin shrinks the shape.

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
      "description": "CollisionShape2D to fit. Created if missing + create:true."
    },
    "source": {
      "type": "string",
      "description": "NodePath to a Sprite2D/AnimatedSprite2D. Auto-detected among siblings if omitted."
    },
    "shape": {
      "type": "string",
      "enum": [
        "rectangle",
        "circle",
        "capsule"
      ],
      "default": "rectangle"
    },
    "margin": {
      "type": "number",
      "default": 0
    },
    "create": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd physics.autofit_collision_shape_2d
```

