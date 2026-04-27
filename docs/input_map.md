# Input Map

### `gd input_map.add_action`

Register a new input action in project.godot.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "name"
  ],
  "properties": {
    "name": {
      "type": "string",
      "description": "Action name, e.g. 'jump'."
    },
    "deadzone": {
      "type": "number",
      "default": 0.5
    }
  }
}
```

**Example:**

```bash
cli/gd input_map.add_action
```

### `gd input_map.add_event`

Attach an input event to an existing action. Every event accepts an optional 'device' field (default -1 = all devices; set 0, 1, etc. for local-multiplayer device-specific bindings). Event shapes: {type:'key', keycode:'A'|'Space'|...}; {type:'mouse_button', button_index:1|2|3}; {type:'joy_button', button_index:0..}; {type:'joy_motion', axis:0..5 or 'left_x'|'left_y'|'right_x'|'right_y'|'trigger_left'|'trigger_right', axis_value:-1.0..1.0} (axis_value sign picks direction).

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "action",
    "event"
  ],
  "properties": {
    "action": {
      "type": "string"
    },
    "event": {
      "type": "object",
      "required": [
        "type"
      ],
      "properties": {
        "type": {
          "type": "string",
          "enum": [
            "key",
            "mouse_button",
            "joy_button",
            "joy_motion"
          ]
        },
        "device": {
          "type": "integer",
          "default": -1,
          "description": "-1 = all devices (default); 0, 1, etc. bind a specific controller for local multiplayer."
        },
        "keycode": {
          "description": "For type='key': 'A', 'Space', 'F1', or int keycode."
        },
        "physical": {
          "type": "boolean",
          "default": true,
          "description": "For type='key': use physical keycode (recommended)."
        },
        "button_index": {
          "type": "integer",
          "description": "For mouse/joy button events."
        },
        "axis": {
          "description": "For type='joy_motion': int 0..5 or 'left_x'|'left_y'|'right_x'|'right_y'|'trigger_left'|'trigger_right'."
        },
        "axis_value": {
          "type": "number",
          "description": "For type='joy_motion': -1.0 to 1.0; sign selects direction that triggers the action."
        }
      }
    }
  }
}
```

**Example:**

```bash
cli/gd input_map.add_event
```

### `gd input_map.list`

List input actions with their events. Defaults to user-defined actions only (filters out Godot's ~90 built-in ui_* defaults). Pass include_builtins:true for the full list.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "include_builtins": {
      "type": "boolean",
      "default": false
    }
  }
}
```

**Example:**

```bash
cli/gd input_map.list
```

### `gd input_map.remove_event`

Remove an event from an action by index. Call input_map_list first to see indices (events are listed in add order).

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "action",
    "event_index"
  ],
  "properties": {
    "action": {
      "type": "string"
    },
    "event_index": {
      "type": "integer"
    }
  }
}
```

**Example:**

```bash
cli/gd input_map.remove_event
```

### `gd input_map.remove_action`

Delete a user-registered input action.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "name"
  ],
  "properties": {
    "name": {
      "type": "string"
    }
  }
}
```

**Example:**

```bash
cli/gd input_map.remove_action
```

