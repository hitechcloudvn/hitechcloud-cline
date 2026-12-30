<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Cline"></p>

# Showcase: HiTechCloud cho Cline

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Agent Plugin để Cline làm việc với tài khoản HiTechCloud của bạn.

Tải về: [PowerPoint](hitechcloud-cline-vi.pptx) · [PDF](hitechcloud-cline-vi.pdf)

## Bớt việc cấu hình trong Cline

| Trước đây | Với dự án này |
| --- | --- |
| Sửa tay tệp cấu hình của Cline | install.py chép plugin vào ~/.agents/plugins |
| Mỗi task lại phải giải thích API HiTechCloud | Skill tự nạp khi gặp việc phù hợp |
| Phải canh từng lệnh gọi để tránh tốn tiền | Rules yêu cầu Cline hỏi trước thao tác tốn tiền hoặc phá huỷ |

## Plugin mang gì cho Cline

<img src="images/features-vi.png" alt="Công cụ tài khoản; 52 Agent Skill; Quy tắc luôn bật; Cline tự cài được">

## Một task chạy thế nào

<img src="images/flow-vi.png" alt="Cài đặt → Xác thực → Giao việc → Duyệt">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| plugin.json, mcp.json | Agent Plugin và máy chủ MCP đi kèm |
| skills/ | 52 skill, ghim phiên bản trong skills.lock |
| rules/hitechcloud.md | Quy tắc an toàn cho mọi task |
| scripts/install.py | Cài plugin, rules hoặc mục MCP, và gỡ ra |
| examples/ | Cấu hình để dán, dùng OAuth hoặc token |

## Cài và đăng nhập

1. Clone repo rồi chạy install.py plugin
2. Mở task mới để Cline thấy máy chủ
3. Bấm Authenticate và chọn quyền
4. Hỏi dịch vụ nào hết hạn trong tháng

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

## Điều cần biết

- **Chế độ token có ghi tệp.** Cline không thay biến trong header nên token nằm trong tệp cấu hình của bạn, quyền 600
- **Chưa có trên marketplace.** Repo đã đủ yêu cầu; HiTechCloud sẽ nộp riêng
- **Plugin cần Cline 3.x.** Bản cũ hơn dùng cấu hình MCP và tệp rules

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-cline-vi.pdf)
