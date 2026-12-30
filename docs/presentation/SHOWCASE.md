<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Cline"></p>

# HiTechCloud for Cline: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

An Agent Plugin that lets Cline work with your HiTechCloud account.

Download: [PowerPoint](hitechcloud-cline-en.pptx) · [PDF](hitechcloud-cline-en.pdf)

## Less setup inside Cline

| Before | With this project |
| --- | --- |
| Edit the Cline settings file by hand | install.py copies the plugin into ~/.agents/plugins |
| Explain the HiTechCloud API in every task | Skills load when the task matches |
| Watch every tool call for a costly one | Rules make Cline ask before paid or destructive actions |

## What the plugin brings to Cline

<img src="images/features-en.png" alt="Account tools; 52 Agent Skills; Always-on rules; Cline can install it">

## How a task runs

<img src="images/flow-en.png" alt="Install → Authenticate → Ask Cline → Approve">

## What is in the repository

| Part | What it does |
| --- | --- |
| plugin.json, mcp.json | The Agent Plugin and its MCP server |
| skills/ | 52 skills pinned in skills.lock |
| rules/hitechcloud.md | Safety rules for every task |
| scripts/install.py | Installs the plugin, rules or MCP entry, and uninstalls them |
| examples/ | Settings to paste, with OAuth or a token |

## Install and sign in

1. Clone the repository and run install.py plugin
2. Start a new Cline task so the server appears
3. Choose Authenticate and pick the scopes
4. Ask for the services that expire this month

```bash
git clone --depth 1 \
  https://github.com/hitechcloudvn/hitechcloud-cline.git
cd hitechcloud-cline

python3 scripts/install.py plugin
python3 scripts/install.py rules     # optional

# or only the MCP server
cline mcp install hitechcloud https://mcp.hitechcloud.vn/mcp \
  --transport streamableHttp --yes
```

## Good to know

- **Token mode writes a file.** Cline does not expand variables in headers, so the token goes into your settings, mode 600
- **Marketplace submission pending.** The repository meets the requirements; HiTechCloud submits it separately
- **Plugin needs Cline 3.x.** Older versions use the MCP settings and the rules file

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-cline-en.pdf)
