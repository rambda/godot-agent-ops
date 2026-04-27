# Theme

### `gd theme.set_color`

Set a color entry in a Theme resource. Wraps Theme.set_color(item, type, color) — e.g. item='font_color', type='Label'.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "item",
    "type",
    "color"
  ],
  "properties": {
    "path": {
      "type": "string",
      "description": "Path to .tres Theme resource."
    },
    "item": {
      "type": "string",
      "description": "Theme item name (e.g. 'font_color', 'bg_color')."
    },
    "type": {
      "type": "string",
      "description": "Control class name (e.g. 'Button', 'Label')."
    },
    "color": {
      "description": "[r,g,b(,a)] or '#hex'."
    }
  }
}
```

**Example:**

```bash
cli/gd theme.set_color
```

### `gd theme.set_constant`

Set an int constant in a Theme resource. E.g. item='h_separation', type='HBoxContainer'.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "item",
    "type",
    "value"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "item": {
      "type": "string"
    },
    "type": {
      "type": "string"
    },
    "value": {
      "type": "integer"
    }
  }
}
```

**Example:**

```bash
cli/gd theme.set_constant
```

### `gd theme.set_font_size`

Set a font-size entry in a Theme resource. E.g. item='font_size', type='Label'.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "item",
    "type",
    "value"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "item": {
      "type": "string"
    },
    "type": {
      "type": "string"
    },
    "value": {
      "type": "integer"
    }
  }
}
```

**Example:**

```bash
cli/gd theme.set_font_size
```

### `gd theme.set_stylebox_flat`

Create (or replace) a StyleBoxFlat on a Theme with the given properties and assign it to theme.<item>.<type>. Saves the usual multi-step StyleBoxFlat setup — e.g. {item: 'normal', type: 'Button', properties: {bg_color: [0.1,0.1,0.12,1], corner_radius_top_left: 8, ...}}.

**Parameters:**

```json
{
  "type": "object",
  "required": [
    "path",
    "item",
    "type"
  ],
  "properties": {
    "path": {
      "type": "string"
    },
    "item": {
      "type": "string"
    },
    "type": {
      "type": "string"
    },
    "properties": {
      "type": "object",
      "additionalProperties": true
    }
  }
}
```

**Example:**

```bash
cli/gd theme.set_stylebox_flat
```

