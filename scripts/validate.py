#!/usr/bin/env python3
import json, pathlib, re, sys

REQUIRED = {"id", "kind", "name", "version", "description", "author"}
KINDS = {"driver", "extension", "theme", "keymap", "language", "mcp-pack"}
root = pathlib.Path("registry")
manifests = sorted(root.rglob("manifest.json"))
if not manifests:
    print("No manifests found")
    sys.exit(1)

ext_ids = set()
parsed = []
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
    if data["kind"] == "extension":
        ext_ids.add(data["id"])
    parsed.append((m, data))

for m, data in parsed:
    if data["kind"] == "driver":
        req = data.get("requires_extension", "")
        if not req:
            print(f"FAIL {m}: driver must declare requires_extension")
            sys.exit(1)
        if req not in ext_ids:
            print(f"FAIL {m}: requires_extension '{req}' does not match any extension in registry")
            sys.exit(1)
    if data["kind"] == "theme":
        for t in data.get("themes", []):
            for k in ("id", "name", "mode", "background", "surface", "sidebar", "border", "primary", "foreground", "muted_foreground"):
                if k not in t:
                    print(f"FAIL {m}: theme entry missing '{k}'")
                    sys.exit(1)

print(f"VALIDATED {len(parsed)} v2 manifests ({len(ext_ids)} extensions)")
