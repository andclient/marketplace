#!/usr/bin/env python3
import json, pathlib, re, sys

REQUIRED = {"id", "kind", "name", "version", "description", "author"}
KINDS = {"driver", "extension", "theme", "keymap", "language", "mcp-pack"}
root = pathlib.Path("registry")
manifests = sorted(root.rglob("manifest.json"))
if not manifests:
    print("No manifests found")
    sys.exit(1)
for m in manifests:
    data = json.loads(m.read_text(encoding="utf-8"))
    missing = REQUIRED - set(data.keys())
    if missing:
        print(f"FAIL {m}: missing {missing}")
        sys.exit(1)
    if data["kind"] not in KINDS:
        print(f"FAIL {m}: invalid kind {data['kind']}")
        sys.exit(1)
    if not re.match(r"^[a-z0-9][a-z0-9._-]{1,95}$", data["id"]):
        print(f"FAIL {m}: invalid id {data['id']}")
        sys.exit(1)
print(f"VALIDATED {len(manifests)} manifests")
