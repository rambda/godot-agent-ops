#!/usr/bin/env python3
"""Generate the unified `gd` CLI entry point.

Outputs:
  cli/gd.py   – core Python script (TCP JSON-RPC client)
  cli/gd.cmd  – Windows batch wrapper
  cli/gd      – Unix shell wrapper (executable)
"""
import os, glob, stat

HOST = "127.0.0.1"
PORT = 9920

GD_PY = '''#!/usr/bin/env python3
"""Godot Agent Tools CLI — unified entry point."""
import sys, json, socket

HOST = "{host}"
PORT = {port}

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {{sys.argv[0]}} <method> [key=value ...]", file=sys.stderr)
        sys.exit(1)

    method = sys.argv[1]
    params = {{}}
    for arg in sys.argv[2:]:
        if '=' in arg:
            k, v = arg.split('=', 1)
            if v.lower() in ('true', 'false'):
                params[k] = v.lower() == 'true'
            elif v.isdigit():
                params[k] = int(v)
            elif v.startswith('[') or v.startswith('{{'):
                params[k] = json.loads(v)
            else:
                params[k] = v

    request = {{"method": method, "params": params}}

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5.0)
    try:
        sock.connect((HOST, PORT))
        sock.sendall((json.dumps(request) + "\\n").encode("utf-8"))

        buffer = b""
        while b"\\n" not in buffer:
            chunk = sock.recv(4096)
            if not chunk:
                break
            buffer += chunk

        line = buffer.split(b"\\n")[0].decode("utf-8")
        response = json.loads(line)
        print(json.dumps(response, indent=2, ensure_ascii=False))
    except Exception as e:
        print(json.dumps({{"error": str(e)}}), file=sys.stderr)
        sys.exit(1)
    finally:
        sock.close()

if __name__ == "__main__":
    main()
'''

GD_CMD = '''@echo off
python "%~dp0\\gd.py" %*
'''

GD_SH = '''#!/bin/sh
python3 "$(dirname "$0")/gd.py" "$@"
'''

def clean(out_dir):
    """Remove everything in cli/ except nothing — we nuke it all."""
    for old in glob.glob(os.path.join(out_dir, "*")):
        if os.path.isdir(old):
            continue
        os.remove(old)
        print(f"Removed: {old}")

def generate():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(repo_root, "cli")
    os.makedirs(out_dir, exist_ok=True)

    clean(out_dir)

    # Core script
    core = os.path.join(out_dir, "gd.py")
    with open(core, "w", encoding="utf-8") as f:
        f.write(GD_PY.format(host=HOST, port=PORT))
    print(f"Generated: {core}")

    # Windows wrapper
    cmd = os.path.join(out_dir, "gd.cmd")
    with open(cmd, "w", encoding="utf-8") as f:
        f.write(GD_CMD)
    print(f"Generated: {cmd}")

    # Unix wrapper
    sh = os.path.join(out_dir, "gd")
    with open(sh, "w", encoding="utf-8") as f:
        f.write(GD_SH)
    os.chmod(sh, os.stat(sh).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(f"Generated: {sh}")

    print("\nDone. 3 files total.")
    print("Usage:")
    print("  gd <method> [key=value ...]")
    print("  gd scene.inspect")
    print("  gd animation.list")
    print("  gd run.scene_headless path=res://Main.tscn quit_after_seconds=2")

if __name__ == "__main__":
    generate()
