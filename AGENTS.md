# AGENTS.md — Quy ước Kiến trúc & Coding Standards (`flet_template`)

## 1. Kiến trúc tổng thể (Thin Pages/Router + Feature-Based Hybrid)
- `src/pages/` & `src/router/`: **Giữ thật mỏng**. Chỉ khai báo `ft.View`, định tuyến (`on_route_change`, `on_view_pop`) và lắp ghép các Custom Control từ `src/features/` và `src/layouts/`.
- `src/features/<feature>/`: Chia theo từng nghiệp vụ độc lập (`api/`, `components/`, `schemas/`, `services/`, `types/`). Mỗi thành viên phụ trách riêng thư mục feature của mình.
- `src/components/ui/`: Các UI Control tái sử dụng toàn ứng dụng (`AppButton`, `AppInput`, ...).
- `src/stores/`: Global reactive state chia sẻ qua `page.pubsub`.
- Import sạch từ gốc `src/` (ví dụ: `from config.env import env`, `from components.ui.app_button import AppButton`).

## 2. Quy chuẩn Flet hiện đại (Flet 1.x)
- **Custom Controls**: Kế thừa `ft.Container`, `ft.Column`, hoặc `ft.Row` để đóng gói UI và sử dụng lifecycle hooks (`did_mount`, `will_unmount`).
- **Enum PascalCase**: Bắt buộc dùng `ft.Icons` và `ft.Colors` (PascalCase). **Cấm tuyệt đối** `ft.icons` hoặc `ft.colors` chữ thường đã deprecated.
- **Async I/O**: Bắt buộc dùng `async def` cho event handlers và `httpx.AsyncClient` cho mọi lời gọi API. **Cấm tuyệt đối** dùng thư viện `requests` đồng bộ gây block UI thread.
- **Entry & Navigation**: Khởi chạy bằng `ft.run(main)`, điều hướng bằng `ft.View`, `page.push_route(...)`, `ft.Button`.

## 3. Validation, Typing & Chất lượng Code
- **Pydantic v2**: Dùng `BaseModel`, `Field`, `ConfigDict`, `BaseSettings`, `SettingsConfigDict`. Không dùng `class Config:` kiểu Pydantic v1.
- **Strict Typing**: Toàn bộ code trong `src/` phải pass `mypy src` với `strict = true`.
- **Lint & Format**: Tuân thủ Ruff (`E, F, I, UP, B, SIM, ASYNC`, `line-length = 100`).
- **Git Commits**: Bắt buộc chuẩn Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, ...).
