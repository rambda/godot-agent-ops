---
name: godot-agent-ops
description: Direct editor control for Godot projects via TCP JSON-RPC.
---

You are accessing the editor directly. When modifying scenes, nodes, resources, signals, or running tests, use the `gd` CLI tool.

## Core principle
- **CRITICAL**: Before using any command, read the corresponding `{baseDir}/docs/<category>.md` file. Do **NOT** guess command names or parameters — always look up the docs first.
- Edit .gd scripts and simple config files with native Read/Edit tools.
- Edit scenes, resources, node trees, signals through the Godot editor via CLI.

## CLI conventions
- `{baseDir}/scripts/gd <category>.<action> key=value ...` (e.g. `gd scene.inspect`, `gd run.scene_headless`)
- Booleans: true/false | Arrays: JSON ["a","b"] | Objects: JSON {"x":1}
- Paths: res://... for project files, user://... for runtime data

## Categories

### scene
- `scene.inspect` — Return node tree as JSON.
- `scene.new` / `scene.open` / `scene.save` / `scene.current`
- `scene.add_node` / `scene.remove_node` / `scene.duplicate_node` / `scene.reparent`
- `scene.instance_packed` — Instance a .tscn as a child node.
- `scene.set_property` / `scene.get_property` — JSON-to-Godot coercion for Vectors, Colors, Resources, etc.
- `scene.build_tree` — Build a subtree atomically. Fails roll back everything.
- `scene.call_method` — Invoke methods on nodes.
- `scene.capture_screenshot`

### run
- `run.scene_headless` — Run scene in child process. Bare (headless) or driven (input injection, screenshots, state dump).

### script
- `script.patch` — {old, new} replacements or full_source overwrite. Parse-checks and auto-restores on failure. Supports dry_run.
- `script.create` — Create .gd with extends/class_name, optionally attach to node.
- `script.attach`

### signal
- `signal.connect` / `signal.disconnect` / `signal.list`

### resource
- `resource.create`
- `resource.set_property` — Same JSON-to-Godot coercion as scene.set_property.
- `resource.call_method` — Invoke method and save (e.g. Curve.add_point).

### refs
- `refs.validate_project` — Scan for broken references, dangling UIDs, bad connections.
- `refs.find_usages`
- `refs.rename` — Move file + rewrite path references, including .uid/.import sidecars.
- `refs.rename_class`

### fs
- `fs.read_text` / `fs.write_text`
- `fs.list` — Enumerate by type with optional glob.

### user_fs
- `user_fs.read` / `user_fs.list`

### autoload
- `autoload.add` / `autoload.remove` / `autoload.list`

### input_map
- `input_map.add_action` / `input_map.add_event` / `input_map.list` / `input_map.remove_event` / `input_map.remove_action`

### animation
- `animation.list`
- `animation.add_animation` / `animation.remove_animation`
- `animation.add_value_track`

### test
- `test.run` — Auto-detect GUT or GdUnit4, return structured results.

### editor
- `editor.state`
- `editor.selection_get` / `editor.selection_set`
- `editor.game_screenshot`
- `editor.reload_filesystem`
- `editor.save_all_scenes`

### project
- `project.get_setting` / `project.set_setting`

### performance
- `performance.monitors`

### logs
- `logs.read` / `logs.clear`

### theme
- `theme.set_color` / `theme.set_constant` / `theme.set_font_size` / `theme.set_stylebox_flat`

### physics
- `physics.autofit_collision_shape_2d` — Size CollisionShape2D to sibling Sprite2D bounds.

### docs
- `docs.class_ref` — Return API (methods, properties, signals, constants) for any Godot class.

### batch
- `batch.execute` — Multiple tool calls in one round trip.

### session
- `__local__.session_list` / `__local__.session_activate` — Multi-editor session switching.

### client — MCP client configuration (for MCP mode only)
When using the `gd` CLI directly, these are irrelevant. Used only when running `server.mjs` via an MCP client.
