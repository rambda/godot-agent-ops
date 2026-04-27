#!/usr/bin/env python3
"""Smoke tests for godot-agent-ops CLI wrappers.
Requires Godot editor running with agent_tools plugin enabled on :9920.
This script creates a temporary test scene, exercises core tools, then cleans up."""
import subprocess, json, sys, os, time

CLI_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cli")

def run(category, action, **kwargs):
    cmd = [sys.executable, os.path.join(CLI_DIR, "gd.py"), f"{category}.{action}"]
    for k, v in kwargs.items():
        # Handle Python keyword conflicts (e.g. _from -> from)
        param_name = k.lstrip('_')
        if isinstance(v, bool):
            cmd.append(f"{param_name}={str(v).lower()}")
        elif isinstance(v, (list, dict)):
            cmd.append(f"{param_name}={json.dumps(v)}")
        else:
            cmd.append(f"{param_name}={v}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    try:
        data = json.loads(result.stdout) if result.stdout else {}
    except json.JSONDecodeError:
        data = {"raw": result.stdout}
    return result.returncode, data, result.stderr

def assert_ok(code, data, stderr, msg=""):
    if code != 0:
        print(f"  FAIL {msg}: exit={code} stderr={stderr.strip()}")
        return False
    if "error" in data and "result" not in data:
        print(f"  FAIL {msg}: {data['error']}")
        return False
    print(f"  PASS {msg}")
    return True

def setup_scene():
    print("\n[Setup] Creating test scene...")
    code, data, err = run("scene", "new", path="res://_test_cli_scene.tscn", root_type="Node2D", root_name="TestRoot", overwrite=True)
    if not assert_ok(code, data, err, "scene.new"):
        return False
    return True

def teardown_scene():
    print("\n[Teardown] Cleaning up...")
    # Close scene without saving changes (removes test nodes)
    run("scene", "close")
    # Delete the temp scene file
    temp_scene = os.path.join(os.getcwd(), "_test_cli_scene.tscn")
    if os.path.exists(temp_scene):
        os.remove(temp_scene)
        print(f"  Removed {temp_scene}")
    # Also clean up .uid file if present
    temp_uid = temp_scene + ".uid"
    if os.path.exists(temp_uid):
        os.remove(temp_uid)
        print(f"  Removed {temp_uid}")

def test_scene_lifecycle():
    print("\n[Test] Scene lifecycle")
    code, data, err = run("scene", "current")
    ok = assert_ok(code, data, err, "scene.current")
    if ok:
        print(f"    → open={data.get('result',{}).get('open')}, path={data.get('result',{}).get('path')}")

    code, data, err = run("scene", "inspect")
    ok = assert_ok(code, data, err, "scene.inspect") and ok
    return ok

def test_node_crud():
    print("\n[Test] Node CRUD")
    # Add
    code, data, err = run("scene", "add_node", type="Node2D", name="TestNode", parent=".")
    ok = assert_ok(code, data, err, "scene.add_node")

    # Get property (node_path is relative to scene root)
    code, data, err = run("scene", "get_property", node_path="TestNode", property="name")
    ok = assert_ok(code, data, err, "scene.get_property") and ok

    # Set property
    code, data, err = run("scene", "set_property", node_path="TestNode", property="position", value="[10,20]")
    ok = assert_ok(code, data, err, "scene.set_property") and ok

    # Duplicate
    code, data, err = run("scene", "duplicate_node", node_path="TestNode", new_name="TestNode2")
    ok = assert_ok(code, data, err, "scene.duplicate_node") and ok

    # Remove duplicated node
    code, data, err = run("scene", "remove_node", node_path="TestNode2")
    ok = assert_ok(code, data, err, "scene.remove_node (dup)") and ok

    # Remove original node
    code, data, err = run("scene", "remove_node", node_path="TestNode")
    ok = assert_ok(code, data, err, "scene.remove_node (orig)") and ok
    return ok

def test_signal():
    print("\n[Test] Signal operations")
    # Add two nodes for signal test
    run("scene", "add_node", type="Button", name="SigButton", parent=".")
    run("scene", "add_node", type="Node2D", name="SigTarget", parent=".")

    # Create a script with the handler method and attach it
    script_path = os.path.join(os.getcwd(), "_test_signal.gd")
    with open(script_path, "w") as f:
        f.write("extends Node2D\n\nfunc _on_pressed():\n\tpass\n")
    run("editor", "reload_filesystem")
    run("script", "attach", node_path="SigTarget", script_path="res://_test_signal.gd")

    # Connect
    code, data, err = run("signal", "connect", _from="SigButton", signal="pressed", to="SigTarget", method="_on_pressed")
    ok = assert_ok(code, data, err, "signal.connect")

    # List
    code, data, err = run("signal", "list", node_path="SigButton")
    ok = assert_ok(code, data, err, "signal.list") and ok

    # Disconnect
    code, data, err = run("signal", "disconnect", _from="SigButton", signal="pressed", to="SigTarget", method="_on_pressed")
    ok = assert_ok(code, data, err, "signal.disconnect") and ok

    # Cleanup nodes
    run("scene", "remove_node", node_path="SigButton")
    run("scene", "remove_node", node_path="SigTarget")
    return ok

def test_batch():
    print("\n[Test] Batch execution")
    calls = [
        {"method": "scene.current", "params": {}},
        {"method": "editor.state", "params": {}}
    ]
    code, data, err = run("batch", "execute", calls=calls)
    return assert_ok(code, data, err, "batch.execute")

def test_refs():
    print("\n[Test] Project validation")
    code, data, err = run("refs", "validate_project")
    return assert_ok(code, data, err, "refs.validate_project")

def test_docs():
    print("\n[Test] ClassDB reference")
    code, data, err = run("docs", "class_ref", class_name="Node2D")
    return assert_ok(code, data, err, "docs.class_ref")

def main():
    print("=" * 55)
    print("Godot Agent Ops CLI Smoke Tests")
    print("=" * 55)

    if not setup_scene():
        print("Setup failed, aborting.")
        return 1

    results = []
    try:
        results.append(test_scene_lifecycle())
        results.append(test_node_crud())
        results.append(test_signal())
        results.append(test_batch())
        results.append(test_refs())
        results.append(test_docs())
    finally:
        teardown_scene()

    print("\n" + "=" * 55)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} passed")
    print("=" * 55)
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
