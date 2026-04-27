# Run

### `gd run.scene_headless`

Run a scene in a child Godot process with structured output. MODES: BARE (default) runs --headless — fast, no window, good for 'does _ready not crash' checks. DRIVEN (anything beyond path + quit_after_seconds) runs under a wrapper driver that can inject scripted input, capture screenshots at multiple frames, dump final scene state as JSON, and use a deterministic RNG seed. SCREENSHOTS: when screenshot(s) requested the subprocess drops --headless and runs with a real (offscreen) window because Godot 4.6's headless mode uses a dummy renderer. Expect a brief window flash. STRUCTURED RESULTS: tool parses stdout for ERROR: / USER ERROR: / SCRIPT ERROR: / WARNING: / USER WARNING: lines and returns them as result.errors and result.warnings arrays so the agent doesn't have to regex the raw output. state_dump:true adds result.final_state with the scene tree + common properties. Event types for input_script: {frame, type: 'action_tap',     action}; {frame, type: 'action_press',   action, strength?}; {frame, type: 'action_release', action}; {frame, type: 'key',            keycode: 'Space'|int, pressed?: true}; {frame, type: 'mouse_click',    position: [x, y], button?: 1}; {frame, type: 'mouse_motion',   position: [x, y]}. BLOCKS the editor for the duration — use small quit_after_seconds (1-5).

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
      "description": "Scene to run, e.g. 'res://Main.tscn'."
    },
    "quit_after_seconds": {
      "type": "number",
      "default": 2,
      "description": "Converted to frames assuming 60 fps. In DRIVEN mode this is also the quit_frame the driver targets."
    },
    "extra_args": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Additional CLI args passed to the child godot process."
    },
    "input_script": {
      "type": "array",
      "description": "Optional: enters DRIVEN mode. Array of event specs keyed by frame. See description for event type shapes.",
      "items": {
        "type": "object",
        "required": [
          "frame",
          "type"
        ],
        "properties": {
          "frame": {
            "type": "integer",
            "description": "0-based frame to fire on."
          },
          "type": {
            "type": "string",
            "enum": [
              "action_press",
              "action_release",
              "action_tap",
              "key",
              "mouse_click",
              "mouse_motion"
            ]
          },
          "action": {
            "type": "string"
          },
          "strength": {
            "type": "number",
            "default": 1
          },
          "keycode": {
            "description": "For type='key': 'A', 'Space', 'F1', or int keycode."
          },
          "pressed": {
            "type": "boolean"
          },
          "button": {
            "type": "integer",
            "description": "Mouse button (1=left, 2=right, 3=middle)."
          },
          "position": {
            "type": "array",
            "description": "[x, y] viewport coordinates."
          }
        }
      }
    },
    "screenshot": {
      "type": "string",
      "description": "Shorthand: one PNG saved at the final frame. Equivalent to screenshots:[{frame: quit_frame, path: ...}]. Triggers offscreen-windowed subprocess (brief window flash)."
    },
    "screenshots": {
      "type": "array",
      "description": "Capture PNGs at multiple specific frames during the run — useful for verifying state transitions (spawn at frame 30, mid-animation at 60, final at 120).",
      "items": {
        "type": "object",
        "required": [
          "frame",
          "path"
        ],
        "properties": {
          "frame": {
            "type": "integer"
          },
          "path": {
            "type": "string"
          }
        }
      }
    },
    "resolution": {
      "type": "string",
      "default": "320x240",
      "description": "Window resolution 'WxH' when screenshots are captured. Default is tiny to minimize offscreen footprint; bump to 1280x720 or similar for UI verification."
    },
    "state_dump": {
      "type": "boolean",
      "default": false,
      "description": "When true, driver writes a JSON snapshot of the final scene tree (name, class, node_path, script, children, plus common props like visible/position/text/value/modulate). Returned as result.final_state. Lets agents verify end state programmatically instead of eyeballing the screenshot."
    },
    "seed": {
      "type": "integer",
      "description": "Optional RNG seed. Set before the target scene is instanced so randi/randf are reproducible. Useful for deterministic tests."
    }
  }
}
```

**Example:**

```bash
cli/gd run.scene_headless
```

