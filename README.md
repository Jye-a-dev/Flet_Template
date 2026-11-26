# Flet Template — Kiến trúc Flet & Python Frontend Chuẩn Production

Template khởi tạo dự án **Flet & Python Frontend** hiện đại, tối ưu cho cả làm việc **Solo** lẫn **Team** (chỉ cần `git clone`, chỉnh `.env`, chạy `uv sync` & `npm install` là bắt đầu code ngay).

---

## Tech Stack

| Thành phần | Công nghệ | Phiên bản (trong `pyproject.toml` / `package.json`) |
| --- | --- | --- |
| UI Framework | `flet[all]` | `>=1.1.3` |
| Async HTTP Client | `httpx` | `>=0.28.1` |
| Validation & Settings | `pydantic` / `pydantic-settings` | `>=2.14.4` / `>=2.16.3` |
| Env Loader | `python-dotenv` | `>=1.2.4` |
| Linter & Formatter | `ruff` | `>=0.17.6` |
| Type Checker | `mypy` (`strict = true`) | `>=2.4.1` |
| Testing | `pytest` / `pytest-asyncio` | `>=9.2.0` / `>=1.5.0` |
| Git Hooks & Commit | `husky`, `lint-staged`, `commitlint` | `^9.1.7`, `^16.4.0`, `^20.5.3` |

---

## Yêu cầu hệ thống

- **Python**: `3.12+` (đồng bộ qua file `.python-version`)
- **uv**: Trình quản lý package & virtualenv tốc độ cao
- **Node.js**: `22+` LTS (đồng bộ qua file `.nvmrc`) — phục vụ `husky`, `lint-staged`, `commitlint` và npm scripts
- **VS Code Extensions (khuyến nghị)**:
  - `charliermarsh.ruff` (Ruff formatter & linter)
  - `ms-python.vscode-pylance` (Pylance strict type checking)
  - `ms-python.python` & `tamasfe.even-better-toml`

---

## Quick Start

```bash
# 1. Clone repository
git clone <your-repo-url>
cd flet_template

# 2. Tạo file .env từ mẫu
cp .env.example .env

# 3. Cài đặt dependencies Python & Node.js (kích hoạt Husky hooks)
uv sync
npm install

# 4. Chạy ứng dụng ở chế độ Development (mặc định http://localhost:5000)
npm run dev
```

Mở trình duyệt và truy cập: `http://localhost:5000`

---

## Cấu hình Biến môi trường (`.env`)

| Biến | Mặc định | Mô tả |
| --- | --- | --- |
| `PORT` | `5000` | Cổng chạy Flet Web server (đọc bởi `scripts/dev.py` & `config/env.py`) |
| `APP_ENV` | `development` | Môi trường chạy ứng dụng (`development`, `staging`, `production`) |
| `APP_URL` | `http://localhost:5000` | URL công khai của ứng dụng frontend |
| `API_BASE_URL` | `http://localhost:8000/api` | Base URL cho `httpx.AsyncClient` trong `src/lib/http_client.py` |

> **Đổi Port nhanh:** Chỉ cần sửa `PORT=5001` (hoặc port mong muốn) trong `.env`, sau đó chạy lại `npm run dev` — không cần sửa bất kỳ dòng code hay script nào.

---

## Cấu trúc thư mục & Nguyên tắc phân chia code

```text
flet_template/
├── assets/                   # Tài nguyên tĩnh (ảnh, font, icon...)
├── scripts/
│   └── dev.py                # Runner đa nền tảng đọc PORT từ .env chạy Flet Web
├── src/
│   ├── components/ui/        # UI Controls tái sử dụng toàn app (AppButton, AppInput)
│   ├── config/env.py         # Validate & export biến môi trường typed (pydantic-settings)
│   ├── features/             # Chia theo nghiệp vụ (mỗi thành viên phụ trách 1 folder)
│   │   └── example/
│   │       ├── api/          # Hàm gọi API async (httpx.AsyncClient)
│   │       ├── components/   # Custom Flet Controls nội bộ của feature
│   │       ├── schemas/      # Pydantic v2 validation schemas
│   │       ├── services/     # Reactive state & business logic của feature
│   │       └── types/        # TypedDict / Dataclasses / Enums riêng
│   ├── layouts/              # Khung giao diện chung (MainLayout, AppBar)
│   ├── lib/                  # Thư viện cấu hình sẵn (http_client.py)
│   ├── pages/                # CHỈ chứa các View định tuyến mỏng (home_page, not_found_page)
│   ├── router/               # Bảng định tuyến tập trung & xử lý page.views
│   ├── stores/               # Global reactive state chia sẻ qua page.pubsub
│   ├── styles/               # Design tokens (Colors, Spacing, Radius) & ft.Theme
│   ├── app_types/            # Global API response models (ApiResponse[T], PaginatedResponse[T])
│   ├── utils/                # Helper tiện ích (style.py)
│   └── main.py               # Entry point khởi động Flet, nạp theme, router & pages
├── AGENTS.md                 # Quy ước kiến trúc dành cho AI Coding Agents
└── CLAUDE.md                 # Kế thừa @AGENTS.md cho Claude Code CLI
```

### Nguyên tắc đặt code đúng chỗ
- **`src/pages/` & `src/router/`**: Chỉ khai báo `ft.View`, định tuyến và lắp ghép layout/feature. Không viết logic nghiệp vụ hoặc gọi API trực tiếp ở đây.
- **`src/features/<tên_feature>/`**: Đặt toàn bộ UI, state, schema, API riêng của một nghiệp vụ. Giúp team làm việc song song không xung đột.
- **`src/components/ui/`**: Chỉ đặt các UI Control dùng chung ở nhiều feature khác nhau (`AppButton`, `AppInput`...).
- **`src/stores/`**: Chỉ đặt state dùng chung toàn cục (ví dụ: theme, phiên đăng nhập, thông báo toàn app).

---

## NPM Scripts

| Lệnh | Tác dụng |
| --- | --- |
| `npm run dev` | Chạy Flet Web dev server theo `PORT` trong `.env` |
| `npm run build` | Build ứng dụng Flet sang bản Web production (`flet build web`) |
| `npm run preview` | Chạy preview server qua `scripts/dev.py` |
| `npm run type-check` | Kiểm tra kiểu tĩnh toàn bộ `src/` bằng `mypy --strict` |
| `npm run lint` | Kiểm tra lint toàn bộ `src/` và `scripts/` bằng `ruff` |
| `npm run format` | Tự động format code Python trong `src/` và `scripts/` bằng `ruff` |

---

## Quy ước Git Commit (Conventional Commits)

Repository sử dụng **Husky + lint-staged + commitlint** để kiểm tra tự động trước khi commit:
- **Pre-commit**: Tự động chạy `ruff check --fix` và `ruff format` trên các file `.py` đã stage.
- **Commit-msg**: Ép buộc thông điệp commit theo chuẩn [Conventional Commits](https://www.conventionalcommits.org/):
  - `feat: thêm màn hình đăng nhập`
  - `fix: sửa lỗi validate email ở form đăng ký`
  - `chore: cập nhật cấu hình ruff`
  - `docs: cập nhật hướng dẫn README`
  - `refactor: tách service quản lý giỏ hàng`
