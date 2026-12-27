#!/usr/bin/env python3
"""Load the plugin with the real Cline CLI and assert what it discovered.

Run with a throwaway HOME (CI does this): installs the plugin through scripts/install.py, then runs
`cline config --json` and checks that Cline reports the HiTechCloud plugin, its nine skills and the
MCP server. Exit code 0 on success.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    cline = os.environ.get("CLINE_BIN", "cline")
    workspace = Path(os.environ["HOME"]) / "ws"
    workspace.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "install.py"), "plugin"], check=True)  # noqa: S603 (own script)
    env = dict(os.environ, CLINE_TRUST_WORKSPACE="1")
    out = subprocess.run(  # noqa: S603 (CLI under test)
        [cline, "config", "--json"], cwd=workspace, env=env, capture_output=True, text=True, timeout=180, check=False
    )
    if out.returncode != 0:
        print(out.stdout, out.stderr, file=sys.stderr)
        return 1
    data = json.loads(out.stdout)
    plugins = [p for p in data.get("plugins", []) if p.get("name") == "hitechcloud" and p.get("agentPlugin")]
    skills = [s for s in data.get("skills", []) if s.get("pluginName") == "hitechcloud"]
    servers = [m for m in data.get("mcp", []) if m.get("pluginName") == "hitechcloud"]
    expected = len([p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()])
    problems = []
    if len(plugins) != 1:
        problems.append("Cline did not load the hitechcloud Agent Plugin")
    if len(skills) != expected:
        problems.append(f"Cline loaded {len(skills)} plugin skills, expected {expected}")
    if [m.get("name") for m in servers] != ["hitechcloud.hitechcloud"]:
        problems.append(f"unexpected MCP servers from the plugin: {servers}")
    for p in problems:
        print(f"ERROR: {p}", file=sys.stderr)
    if not problems:
        print(f"Cline loaded plugin hitechcloud: {len(skills)} skills, MCP server {servers[0]['name']}.")
        print(plugins[0]["description"])
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
