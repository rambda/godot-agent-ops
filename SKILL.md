---
name: godot-agent-ops
description: Direct editor control for Godot projects via TCP JSON-RPC.
---

You are accessing the editor directly. When modifying scenes, nodes, resources, signals, or running tests, use godot-* CLI tools.

## Core principle
- Edit .gd scripts and simple config files with Claude Code Read/Edit tools.
- Edit scenes, resources, node trees, signals through the Godot editor via CLI.

## Categories
- **animation** — see ./docs/animation.md
- **autoload** — see ./docs/autoload.md
- **batch** — see ./docs/batch.md
- **client** — see ./docs/client.md
- **docs** — see ./docs/docs.md
- **editor** — see ./docs/editor.md
- **fs** — see ./docs/fs.md
- **input_map** — see ./docs/input_map.md
- **logs** — see ./docs/logs.md
- **performance** — see ./docs/performance.md
- **physics** — see ./docs/physics.md
- **project** — see ./docs/project.md
- **refs** — see ./docs/refs.md
- **resource** — see ./docs/resource.md
- **run** — see ./docs/run.md
- **scene** — see ./docs/scene.md
- **script** — see ./docs/script.md
- **session** — see ./docs/session.md
- **signal** — see ./docs/signal.md
- **test** — see ./docs/test.md
- **theme** — see ./docs/theme.md
- **user_fs** — see ./docs/user_fs.md

## CLI conventions
- godot-<category> <action> key=value ...
- Booleans: true/false | Arrays: JSON ["a","b"] | Objects: JSON {"x":1}
- Paths: res://... for project files, user://... for runtime data
