# Batch

### `gd batch.execute`

Run multiple tool calls in one round trip. Each call is dispatched server-side and results are returned in order. Useful when you know the exact sequence you want — saves TCP round trips vs. parallel MCP calls.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "calls"
  ],
  "properties": {
    "calls": {
      "type": "array",
      "items": {
        "type": "object",
        "required": [
          "method"
        ],
        "properties": {
          "method": {
            "type": "string",
            "description": "Dotted method name (e.g. 'scene.add_node')."
          },
          "params": {
            "type": "object"
          }
        }
      }
    },
    "stop_on_error": {
      "type": "boolean",
      "default": false,
      "description": "Halt the batch on the first failure. Default keeps going."
    }
  }
}
```

**Example:**

```bash
cli/gd batch.execute
```

