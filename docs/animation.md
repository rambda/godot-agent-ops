# Animation

### `gd animation.list`

List animations on an AnimationPlayer node with their tracks.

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
cli/gd animation.list
```

### `gd animation.add_animation`

Create an empty animation in the player's library. Use animation_add_value_track to populate it.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "name"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "length": {
      "type": "number",
      "default": 1
    },
    "library": {
      "type": "string",
      "default": "",
      "description": "Library name; '' is the default library."
    }
  }
}
```

**Example:**

```bash
cli/gd animation.add_animation
```

### `gd animation.remove_animation`

Delete an animation from an AnimationPlayer.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "name"
  ],
  "properties": {
    "node_path": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "library": {
      "type": "string",
      "default": ""
    }
  }
}
```

**Example:**

```bash
cli/gd animation.remove_animation
```

### `gd animation.add_value_track`

Add a value track to an animation that animates a property on a target node. target_node is resolved relative to the AnimationPlayer's root. Auto-extends the animation's length if keyframes go past it.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "node_path",
    "animation",
    "target_node",
    "property",
    "keyframes"
  ],
  "properties": {
    "node_path": {
      "type": "string",
      "description": "AnimationPlayer node path."
    },
    "animation": {
      "type": "string",
      "description": "Animation name — use 'lib/anim' for non-default libraries."
    },
    "target_node": {
      "type": "string",
      "description": "NodePath to animated node, relative to the player's root."
    },
    "property": {
      "type": "string",
      "description": "Property name to animate."
    },
    "keyframes": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "time",
          "value"
        ],
        "properties": {
          "time": {
            "type": "number"
          },
          "value": {
            "description": "Property value at this time."
          },
          "easing": {
            "type": "number",
            "default": 1,
            "description": "Transition curve; 1.0 = linear."
          }
        }
      }
    }
  }
}
```

**Example:**

```bash
cli/gd animation.add_value_track
```

