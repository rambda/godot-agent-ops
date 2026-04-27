# Performance

### `gd performance.monitors`

Read Godot's Performance monitors (FPS, frame time, memory, object/node counts, draw calls, etc.). Default returns a common set; pass 'monitors' with specific names (fps, frame_time, mem_static, draw_calls, orphan_nodes, ...) for targeted reads.

**Parameters:**

```json
{
  "type": "object",
  "properties": {
    "monitors": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Optional subset of monitor names. Full list: fps, frame_time, physics_time, mem_static, mem_static_max, objects, resources, nodes, orphan_nodes, draw_calls, primitives, 2d_items, 2d_draw_calls, video_mem, audio_latency, physics_2d_active_objects, physics_3d_active_objects."
    }
  }
}
```

**Example:**

```bash
cli/gd performance.monitors
```

