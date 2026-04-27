#!/usr/bin/env python3
"""Godot Agent Tools CLI — unified entry point."""
import sys, json, socket

HOST = "127.0.0.1"
PORT = 9920

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <method> [key=value ...]", file=sys.stderr)
        sys.exit(1)

    method = sys.argv[1]
    params = {}
    for arg in sys.argv[2:]:
        if '=' in arg:
            k, v = arg.split('=', 1)
            if v.lower() in ('true', 'false'):
                params[k] = v.lower() == 'true'
            elif v.isdigit():
                params[k] = int(v)
            elif v.startswith('[') or v.startswith('{'):
                params[k] = json.loads(v)
            else:
                params[k] = v

    request = {"method": method, "params": params}

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5.0)
    try:
        sock.connect((HOST, PORT))
        sock.sendall((json.dumps(request) + "\n").encode("utf-8"))

        buffer = b""
        while b"\n" not in buffer:
            chunk = sock.recv(4096)
            if not chunk:
                break
            buffer += chunk

        line = buffer.split(b"\n")[0].decode("utf-8")
        response = json.loads(line)
        if "error" in response:
            print(json.dumps(response["error"], indent=2, ensure_ascii=False), file=sys.stderr)
            sys.exit(1)
        print(json.dumps(response.get("result"), indent=2, ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)
    finally:
        sock.close()

if __name__ == "__main__":
    main()
