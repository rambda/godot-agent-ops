# Godot Agent Ops — Skill Compatibility Layer

A [Claude Code skill](https://docs.anthropic.com/en/docs/claude-code/skills) (and general agent-skills) compatibility layer for the [Godot Agent Tools](https://github.com/BlakeBukowsky/GodotTools) ecosystem.

Once installed, your agent automatically knows how to edit Godot scenes, scripts, resources, and signals through the editor's real APIs — without hand-editing `.tscn` / `.tres` / `project.godot` as plain text.

---

## Prerequisites

You **must** have a Godot Agent Tools plugin running in your Godot editor before this skill can do anything. Pick one:

1. **Blake's original** — install from the Godot Asset Library (search "Agent Tools") or clone [BlakeBukowsky/GodotTools](https://github.com/BlakeBukowsky/GodotTools).
2. **My fork** (WIP) — adds LSP diagnostics (`lsp_diagnostics`) and a DAP-style debugger suite (`fetch_console`, `clear_console`, `evaluate_expression`, `set_breakpoints`, `get_stack_trace`, `get_variables` (local/member), `continue_execution`, `step_over`, `step_into`).

In either case, enable the plugin in *Project Settings → Plugins* and confirm the Output panel shows:

```
[agent_tools] listening on 127.0.0.1:9920
```

---

## What it does

Functionally equivalent to Blake's Godot Agent Tools MCP server — your agent can create scenes, edit nodes, wire signals, patch scripts, manage resources, run headless tests, capture screenshots, and so on.

The difference is **progressive disclosure** instead of dumping 70+ tool schemas into context all at once:

- **`SKILL.md`** — lightweight entry point with the core workflow and CLI convention.
- **`docs/*.md`** — per-namespace references loaded on demand when the agent needs details.

This keeps the context footprint small and the model's attention focused on what matters.

---

## Install

```bash
npx skills add MintSoda/godot-agent-ops
```

Then restart your agent so the skill registers.

### Per-agent examples

| Agent | Install command |
|---|---|
| **Claude Code** | `npx skills add MintSoda/godot-agent-ops -a claude-code` |
| **Codex** | `npx skills add MintSoda/godot-agent-ops -a codex` |
| **Cursor** | `npx skills add MintSoda/godot-agent-ops -a cursor` |
| **Windsurf** | `npx skills add MintSoda/godot-agent-ops -a windsurf` |
| **Augment** | `npx skills add MintSoda/godot-agent-ops -a augment` |
| **Gemini CLI** | `npx skills add MintSoda/godot-agent-ops -a gemini-cli` |
| **Antigravity** | `npx skills add MintSoda/godot-agent-ops -a antigravity` |
| **Trae** | `npx skills add MintSoda/godot-agent-ops -a trae` |
| **Kilo Code** | `npx skills add MintSoda/godot-agent-ops -a kilo` |
| **Qoder** | `npx skills add MintSoda/godot-agent-ops -a qoder` |
| **Kiro CLI** | `npx skills add MintSoda/godot-agent-ops -a kiro-cli` |

> **Kiro CLI users:** After installing, manually add the skill path to your custom agent's `resources` in `.kiro/agents/<agent>.json`:
> ```json
> { "resources": ["skill://.kiro/skills/godot-agent-ops/SKILL.md"] }
> ```

Install globally (available in all projects):

```bash
npx skills add MintSoda/godot-agent-ops -g -a claude-code
```

Or install only this specific skill from the repo:

```bash
npx skills add MintSoda/godot-agent-ops --skill godot-agent-ops -a claude-code
```

---

## How it works

```
Agent (with skill loaded)
    │  "gd scene.inspect"
    ▼
cli/gd.py ──TCP──► Godot Editor (127.0.0.1:9920)
    │                │
    ◄──JSON-RPC─────┘
```

The `gd` command is a thin Python socket client bundled in `cli/gd.py`. It converts agent instructions to JSON-RPC and sends them straight to the Godot editor's TCP server. No Node.js, no MCP shim, no `npx` — just a Python script talking to Godot.

---

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `Connection refused` | Godot editor isn't running, or the plugin isn't enabled. Check the Output panel for `[agent_tools] listening on 127.0.0.1:9920`. |
| `method not found` | Plugin is out of date, or the registry cached an old dispatch table — toggle the plugin off/on in *Project Settings → Plugins*. |

---

## For contributors

### `tool_scripts/generate-docs.mjs`

Parses the MCP server's `TOOLS` array and emits per-namespace markdown docs into `docs/`. Run it when new tools are added upstream:

```bash
cd tool_scripts
node generate-docs.mjs
```

### `tool_scripts/generate-scripts.py`

Generates the unified `gd` CLI entry point (`cli/gd.py`, `cli/gd.cmd`, `cli/gd`). The generated client is already committed; re-run only if you need to change the host/port defaults:

```bash
cd tool_scripts
python generate-scripts.py
```

---

## License

MIT
