# Test

### `gd test.run`

Detect and run a GDScript test framework (GUT or GdUnit4), return structured results. Auto-detects the installed framework (via addons/gut or addons/gdUnit4), can be forced via 'framework'. Returns {total, passed, failed, skipped, failures: [{name, file, line, message}], raw_output}. Higher level than run.scene_headless — understands the framework's test concepts and summary format instead of asking you to parse stdout.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "framework": {
      "type": "string",
      "enum": [
        "auto",
        "gut",
        "gdunit4"
      ],
      "default": "auto"
    },
    "directory": {
      "type": "string",
      "description": "Test directory (defaults to 'res://test')."
    },
    "pattern": {
      "type": "string",
      "description": "Filename pattern (framework-specific default)."
    },
    "timeout_seconds": {
      "type": "integer",
      "default": 60
    }
  }
}
```

**Example:**

```bash
cli/gd test.run
```

