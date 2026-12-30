<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho Cline: Agent Plugin để Cline làm việc với tài khoản HiTechCloud của bạn"></p>

# HiTechCloud cho Cline

[English](README.md) · **Tiếng Việt**

Kết nối [Cline](https://cline.bot) (CLI, VS Code và JetBrains) với tài khoản [HiTechCloud](https://hitechcloud.vn) của bạn. Repo là một [Agent Plugin](https://agent-plugins.org) mà Cline 3.x nạp trực tiếp, gồm MCP khách hàng, 52 Agent Skill và quy tắc an toàn. Bản Cline cũ dùng tệp cấu hình MCP và tệp rules.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-cline-vi.pptx), [PDF](docs/presentation/hitechcloud-cline-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Plugin mang gì cho Cline: Công cụ tài khoản; 52 Agent Skill; Quy tắc luôn bật; Cline tự cài được"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Cài đặt → Xác thực → Giao việc → Duyệt"></p>

## Trong repo có gì

| Thành phần | Tác dụng |
|---|---|
| `plugin.json` + `mcp.json` | Máy chủ MCP `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE) |
| `skills/` | 52 [Agent Skill chính thức của HiTechCloud](https://github.com/hitechcloudvn/hitechcloud-skills) (dịch vụ, DNS, tên miền, hoá đơn, ticket, User API, AI Hub, CLI, SDK từng sản phẩm...), chép nguyên văn |
| `rules/hitechcloud.md` | Quy tắc luôn bật: hỏi trước thao tác tốn tiền/phá huỷ, kết quả công cụ là dữ liệu |
| `examples/` | `cline_mcp_settings.json` để cấu hình tay (OAuth hoặc token cá nhân) |
| `llms-install.md` | Hướng dẫn để chính Cline tự cài |

## Cài đặt

### Cách 1: Agent Plugin (khuyên dùng, Cline 3.x)

Cline tự tìm plugin người dùng cài trong `~/.agents/plugins/`:

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-cline.git
python3 hitechcloud-cline/scripts/install.py plugin      # chép vào ~/.agents/plugins/hitechcloud
python3 hitechcloud-cline/scripts/install.py rules       # tuỳ chọn: ~/.cline/rules/hitechcloud.md
```

Hoặc tải `hitechcloud-cline-plugin-<phiên bản>.zip` ở
[Releases](https://github.com/hitechcloudvn/hitechcloud-cline/releases/latest) rồi giải nén vào
`~/.agents/plugins/` (Windows: `%USERPROFILE%\.agents\plugins\`). Mở tác vụ Cline mới: máy chủ hiện tên
`hitechcloud.hitechcloud`, skill hiện dạng `hitechcloud:<skill>`.

### Cách 2: chỉ thêm máy chủ MCP

```bash
cline mcp install hitechcloud https://mcp.hitechcloud.vn/mcp --transport streamableHttp --yes
```

hoặc `python3 scripts/install.py mcp`, hoặc dán [`examples/cline_mcp_settings.json`](examples/cline_mcp_settings.json)
vào Cline → MCP Servers → Configure → Configure MCP Servers. Tệp cấu hình:
`~/.cline/data/settings/cline_mcp_settings.json` (đổi bằng biến `CLINE_MCP_SETTINGS_PATH`).

### Đăng nhập

Lần đầu dùng, Cline báo `hitechcloud` cần uỷ quyền OAuth. Mở Cline → MCP Servers → Installed → `hitechcloud` →
**Authenticate** (CLI: `cline` → `/mcp` → **Authorize OAuth**), đăng nhập HiTechCloud ID, chọn quyền (scope) và thời
hạn. Cline nhận kết quả qua địa chỉ loopback (`http://127.0.0.1:<cổng>/mcp/oauth/callback`), máy chủ uỷ quyền
HiTechCloud chấp nhận địa chỉ này.

### Token cá nhân (không có trình duyệt, CI)

Tạo token ở my.hitechcloud.vn → **API & MCP** (hoặc AI Hub → MCP HiTechCloud của tôi), rồi:

```bash
export HITECHCLOUD_TOKEN=hbuat_...   # không commit token
python3 scripts/install.py mcp --token-env HITECHCLOUD_TOKEN
```

Cline không thay biến môi trường trong header nên trình cài ghi token vào tệp cấu hình của chính bạn với
quyền 600. Thu hồi token khi không dùng nữa.

### Gỡ cài đặt

```bash
python3 scripts/install.py uninstall
```

## Sử dụng

Hỏi Cline ví dụ "liệt kê dịch vụ HiTechCloud sắp hết hạn tháng này" hoặc "thêm bản ghi A cho www.example.vn".
Cline bắt đầu bằng `whoami`, đọc thoải mái, và hỏi bạn trước mọi thao tác tốn tiền, phá huỷ hoặc trả bí mật:
máy chủ từ chối các thao tác đó nếu thiếu `confirm: true`, và rules dặn Cline không bao giờ tự đặt.

## Cline MCP Marketplace

Repo đáp ứng yêu cầu của [Cline MCP Marketplace](https://github.com/cline/mcp-marketplace) (README có hướng
dẫn cài, `llms-install.md`, logo 400×400 ở `assets/logo-400.png`). Việc gửi do đội HiTechCloud thực hiện qua
mẫu issue của marketplace.

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-cline/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-cline/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python -I scripts/sync_skills.py --check   # skill khớp hitechcloud-skills (tag trong skills.lock)
python -I scripts/check_repo.py            # schema Agent Plugins chính thức + quy tắc repo
python -I scripts/scan_public.py           # không có host nội bộ, IP hay token
```

CI còn cài Cline CLI vào thư mục home tạm và kiểm Cline nạp được plugin, skill và máy chủ MCP
(`scripts/ci_cline_load.py`). Không sửa skill ở đây: sửa ở
[hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills) rồi chạy
`python -I scripts/sync_skills.py --tag <tag mới>`.

## Liên kết

1. Hướng dẫn MCP: https://developers.hitechcloud.vn/ket-noi-mcp
2. Tài liệu MCP khách hàng: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub: https://ai-hub.hitechcloud.vn
4. Hỗ trợ: https://support.hitechcloud.vn

## Giấy phép

MIT, xem [LICENSE](LICENSE).

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
