#!/usr/bin/env python3
"""Install HiTechCloud for Cline (standard library only, Python 3.9+).

Subcommands:
  plugin     Copy the Agent Plugin (plugin.json, mcp.json, skills/) to ~/.agents/plugins/hitechcloud.
             Cline (CLI and VS Code/JetBrains extensions) loads it automatically.
  mcp        Add only the MCP server to cline_mcp_settings.json (keeps every other server).
  rules      Copy the HiTechCloud rules to ~/.cline/rules (or <project>/.cline/rules with --project).
  uninstall  Remove what the commands above added.

OAuth is the default: no secret is written anywhere. `mcp --token-env NAME` reads a personal access
token from the environment variable NAME and stores it in your own Cline settings file (Cline does not
expand variables in headers), with permissions 600.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "hitechcloud"
URL = "https://mcp.hitechcloud.vn/mcp"
PLUGIN_FILES = ("plugin.json", "mcp.json")


def home() -> Path:
    return Path(os.environ.get("HOME") or Path.home())


def plugin_dir() -> Path:
    return home() / ".agents" / "plugins" / NAME


def cline_dir() -> Path:
    return Path(os.environ["CLINE_DIR"]) if os.environ.get("CLINE_DIR") else home() / ".cline"


def settings_path() -> Path:
    if os.environ.get("CLINE_MCP_SETTINGS_PATH"):
        return Path(os.environ["CLINE_MCP_SETTINGS_PATH"])
    data = Path(os.environ["CLINE_DATA_DIR"]) if os.environ.get("CLINE_DATA_DIR") else cline_dir() / "data"
    return data / "settings" / "cline_mcp_settings.json"


def rules_target(project: str | None) -> Path:
    base = Path(project) / ".cline" / "rules" if project else cline_dir() / "rules"
    return base / f"{NAME}.md"


def say(msg: str) -> None:
    print(msg)


def install_plugin(dry: bool) -> int:
    target = plugin_dir()
    if target.exists():
        manifest = target / "plugin.json"
        try:
            existing = json.loads(manifest.read_text(encoding="utf-8")).get("name")
        except (OSError, ValueError):
            existing = None
        if existing != NAME:
            print(f"{target} exists and is not the HiTechCloud plugin; not touching it.", file=sys.stderr)
            return 1
    say(f"Install Agent Plugin -> {target}")
    if dry:
        return 0
    staging = target.with_name(f".{NAME}.new")
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)
    for name in PLUGIN_FILES:
        shutil.copy2(ROOT / name, staging / name)
    shutil.copytree(ROOT / "skills", staging / "skills", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if target.exists():
        shutil.rmtree(target)
    staging.rename(target)
    say("Done. Start a new Cline task; connect the server when Cline asks you to authorize (OAuth).")
    return 0


def load_json(path: Path) -> dict:
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as err:
        raise SystemExit(f"{path} is not valid JSON ({err}); fix it by hand first.") from err
    if not isinstance(data, dict):
        raise SystemExit(f"{path} does not contain a JSON object; fix it by hand first.")
    return data


def write_json(path: Path, data: dict, private: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    backup = path.with_name(path.name + ".before-hitechcloud")
    if path.exists() and not backup.exists():
        # One backup of the file as it was before HiTechCloud touched it (never holds our token).
        shutil.copy2(path, backup)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if private:
        tmp.chmod(stat.S_IRUSR | stat.S_IWUSR)
    tmp.replace(path)


def install_mcp(token_env: str | None, dry: bool) -> int:
    path = settings_path()
    entry: dict = {"type": "streamableHttp", "url": URL, "disabled": False, "timeout": 60, "autoApprove": []}
    if token_env:
        token = os.environ.get(token_env, "").strip()
        if not token:
            print(f"Environment variable {token_env} is empty.", file=sys.stderr)
            return 1
        entry["headers"] = {"Authorization": f"Bearer {token}"}
    data = load_json(path)
    servers = data.setdefault("mcpServers", {})
    if not isinstance(servers, dict):
        raise SystemExit(f"'mcpServers' in {path} is not an object; fix it by hand first.")
    servers[NAME] = entry
    shown = dict(entry, headers={"Authorization": "Bearer ***"}) if token_env else entry
    say(f"Add MCP server '{NAME}' to {path}:\n{json.dumps(shown, indent=2)}")
    if dry:
        return 0
    write_json(path, data, private=bool(token_env))
    if token_env:
        say(f"Token stored in {path} (mode 600). Revoke it in my.hitechcloud.vn if this machine is shared.")
    else:
        say("Open Cline > MCP Servers > Installed > hitechcloud > Authenticate (sign in with HiTechCloud ID).")
    return 0


def install_rules(project: str | None, dry: bool) -> int:
    target = rules_target(project)
    say(f"Copy rules -> {target}")
    if not dry:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / "rules" / f"{NAME}.md", target)
    return 0


def uninstall(project: str | None, dry: bool) -> int:
    target = plugin_dir()
    if (target / "plugin.json").exists():
        say(f"Remove {target}")
        if not dry:
            shutil.rmtree(target)
    path = settings_path()
    data = load_json(path)
    if isinstance(data.get("mcpServers"), dict) and NAME in data["mcpServers"]:
        say(f"Remove '{NAME}' from {path}")
        if not dry:
            del data["mcpServers"][NAME]
            write_json(path, data, private=True)
    rules = rules_target(project)
    if rules.exists():
        say(f"Remove {rules}")
        if not dry:
            rules.unlink()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["plugin", "mcp", "rules", "uninstall"])
    parser.add_argument("--token-env", help="mcp: read a personal access token from this environment variable")
    parser.add_argument("--project", help="rules/uninstall: project directory instead of the global rules")
    parser.add_argument("--dry-run", action="store_true", help="show what would change")
    args = parser.parse_args(argv)
    if args.command == "plugin":
        return install_plugin(args.dry_run)
    if args.command == "mcp":
        return install_mcp(args.token_env, args.dry_run)
    if args.command == "rules":
        return install_rules(args.project, args.dry_run)
    return uninstall(args.project, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
