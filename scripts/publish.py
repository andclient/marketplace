#!/usr/bin/env python3
import json, os, pathlib, sys, urllib.request

endpoint = os.environ.get("MARKETPLACE_PUBLISH_URL", "https://aaclient.cc.cd/api/v1/marketplace/publish")
token = os.environ["MARKETPLACE_PUBLISH_TOKEN"]
sha = os.environ.get("GITHUB_SHA", "")

manifests = sorted(pathlib.Path("registry").rglob("manifest.json"))
for m in manifests:
    data = json.loads(m.read_text(encoding="utf-8"))
    if sha:
        data["commit_sha"] = sha
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "andclient-registry-publisher/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"PUBLISHED {data['id']}@{data['version']} -> HTTP {resp.status}")
