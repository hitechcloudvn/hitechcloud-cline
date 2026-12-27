#!/usr/bin/env python3
"""Repository checks for hitechcloud-cline.

1. plugin.json and mcp.json validate against the official Agent Plugins 1.0.0 JSON Schemas
   (https://agent-plugins.org/schemas/1.0.0/), the version Cline's loader accepts.
2. examples/*.json validate against schemas/cline-mcp-settings.schema.json.
3. VERSION, plugin.json and CHANGELOG.md agree; skills folders match their names.
4. llms-install.md and README point at the MCP URL; assets/logo-400.png is a 400x400 PNG.
"""

from __future__ import annotations

import json
import struct
import sys
import urllib.request
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_BASE = "https://agent-plugins.org/schemas/1.0.0/"
URL = "https://mcp.hitechcloud.vn/mcp"
errors: list[str] = []


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        errors.append(f"{path.relative_to(ROOT)}: {err}")
        return None


def remote_schema(name: str) -> dict:
    req = urllib.request.Request(SCHEMA_BASE + name, headers={"User-Agent": "hitechcloud-ci"})
    with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310 (fixed https URL)
        return json.loads(r.read())


def validate(instance, schema: dict, label: str) -> None:
    validator = jsonschema.Draft202012Validator(schema)
    for err in validator.iter_errors(instance):
        errors.append(f"{label}: {err.json_path}: {err.message}")


def main() -> int:
    manifest = load(ROOT / "plugin.json")
    mcp = load(ROOT / "mcp.json")
    if manifest is not None:
        validate(manifest, remote_schema("plugin.schema.json"), "plugin.json")
    if mcp is not None:
        validate(mcp, remote_schema("mcp.schema.json"), "mcp.json")
        if mcp.get("mcpServers", {}).get("hitechcloud", {}).get("url") != URL:
            errors.append("mcp.json: hitechcloud server must point at " + URL)

    local = load(ROOT / "schemas" / "cline-mcp-settings.schema.json")
    for example in sorted((ROOT / "examples").glob("*.json")):
        data = load(example)
        if data is not None and local is not None:
            validate(data, local, str(example.relative_to(ROOT)))

    version = (ROOT / "VERSION").read_text().strip()
    if manifest and manifest.get("version") != version:
        errors.append(f"plugin.json version {manifest.get('version')} != VERSION {version}")
    if f"## [{version}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md has no entry for {version}")

    for skill in sorted((ROOT / "skills").iterdir()):
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        if f"\nname: {skill.name}\n" not in text:
            errors.append(f"skills/{skill.name}/SKILL.md: name does not match folder")

    for doc in ("README.md", "README.vi.md", "llms-install.md"):
        if URL not in (ROOT / doc).read_text(encoding="utf-8"):
            errors.append(f"{doc} does not mention {URL}")

    png = (ROOT / "assets" / "logo-400.png").read_bytes()
    if png[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", png[16:24]) != (400, 400):
        errors.append("assets/logo-400.png must be a 400x400 PNG (Cline MCP Marketplace)")

    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if not errors:
        print("All repository checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
