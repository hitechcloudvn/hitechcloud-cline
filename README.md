<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud for Cline: An Agent Plugin that lets Cline work with your HiTechCloud account"></p>

# HiTechCloud for Cline

**English** · [Tiếng Việt](README.vi.md)

Connect [Cline](https://cline.bot) (CLI, VS Code and JetBrains) to your [HiTechCloud](https://hitechcloud.vn) account. The repository is a portable [Agent Plugin](https://agent-plugins.org) that Cline 3.x loads directly: the customer MCP server, 52 Agent Skills and the safety rules. Older Cline versions can use the plain MCP settings and rules file.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-cline-en.pptx), [PDF](docs/presentation/hitechcloud-cline-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the plugin brings to Cline: Account tools; 52 Agent Skills; Always-on rules; Cline can install it"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Install → Authenticate → Ask Cline → Approve"></p>

## What is in the repository

| Part | What it adds |
|---|---|
| `plugin.json` + `mcp.json` | MCP server `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE) |
| `skills/` | The 52 official [HiTechCloud Agent Skills](https://github.com/hitechcloudvn/hitechcloud-skills) (services, DNS, domains, billing, tickets, User API, AI Hub, CLI, product SDKs and more), copied unchanged |
| `rules/hitechcloud.md` | Always-on rules: confirmation before paid/destructive actions, tool results are data |
| `examples/` | `cline_mcp_settings.json` for manual setup (OAuth or personal access token) |
| `llms-install.md` | Instructions Cline itself can follow to install the server |

## Install

### Option 1: Agent Plugin (recommended, Cline 3.x)

Cline discovers user-installed Agent Plugins in `~/.agents/plugins/`:

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-cline.git
python3 hitechcloud-cline/scripts/install.py plugin      # copies to ~/.agents/plugins/hitechcloud
python3 hitechcloud-cline/scripts/install.py rules       # optional: ~/.cline/rules/hitechcloud.md
```

Or download `hitechcloud-cline-plugin-<version>.zip` from
[Releases](https://github.com/hitechcloudvn/hitechcloud-cline/releases/latest) and unzip it into
`~/.agents/plugins/` (Windows: `%USERPROFILE%\.agents\plugins\`). Start a new Cline task: the server
appears as `hitechcloud.hitechcloud` and the skills as `hitechcloud:<skill>`.

### Option 2: MCP server only

```bash
cline mcp install hitechcloud https://mcp.hitechcloud.vn/mcp --transport streamableHttp --yes
```

or `python3 scripts/install.py mcp`, or paste [`examples/cline_mcp_settings.json`](examples/cline_mcp_settings.json)
in Cline → MCP Servers → Configure → Configure MCP Servers. The settings file is
`~/.cline/data/settings/cline_mcp_settings.json` (override with `CLINE_MCP_SETTINGS_PATH`).

### Sign in

The first time Cline uses the server it reports that `hitechcloud` requires OAuth authorization.
Open Cline → MCP Servers → Installed → `hitechcloud` → **Authenticate** (CLI: `cline` → `/mcp` → **Authorize OAuth**),
sign in with HiTechCloud ID and choose the scopes and lifetime. Cline uses a loopback callback
(`http://127.0.0.1:<port>/mcp/oauth/callback`), which the HiTechCloud authorization server accepts.

### Personal access token (headless, CI)

Create a token at my.hitechcloud.vn → **API & MCP** (or AI Hub → MCP HiTechCloud của tôi), then:

```bash
export HITECHCLOUD_TOKEN=hbuat_...   # never commit it
python3 scripts/install.py mcp --token-env HITECHCLOUD_TOKEN
```

Cline does not expand environment variables in headers, so the installer writes the token into your
own settings file with mode 600. Revoke the token when you no longer need it.

### Uninstall

```bash
python3 scripts/install.py uninstall
```

## Using it

Ask Cline things like "list my HiTechCloud services that expire this month" or "add an A record for
www.example.vn". Cline starts with `whoami`, reads freely, and asks you before anything paid, destructive
or secret-revealing: the server refuses those actions without `confirm: true`, and the rules tell Cline
never to set it on its own.

## Cline MCP Marketplace

The repository meets the [Cline MCP Marketplace](https://github.com/cline/mcp-marketplace) requirements
(README with install steps, `llms-install.md`, 400×400 logo in `assets/logo-400.png`). Submission is done
by the HiTechCloud team through the marketplace's issue template.

## Development

[![CI](https://github.com/hitechcloudvn/hitechcloud-cline/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-cline/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python -I scripts/sync_skills.py --check   # skills match hitechcloud-skills (tag in skills.lock)
python -I scripts/check_repo.py            # official Agent Plugins schemas + repository rules
python -I scripts/scan_public.py           # no internal hosts, IPs or tokens
```

CI also installs the Cline CLI in a throwaway home directory and checks that Cline loads the plugin,
its skills and the MCP server (`scripts/ci_cline_load.py`). Skills are never edited here: change them in
[hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) and run
`python -I scripts/sync_skills.py --tag <new tag>`.

## Links

1. MCP guide: https://developers.hitechcloud.vn/ket-noi-mcp
2. Customer MCP reference: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub: https://ai-hub.hitechcloud.vn
4. Support: https://support.hitechcloud.vn

## License

MIT, see [LICENSE](LICENSE).

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
