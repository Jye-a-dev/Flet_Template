## Mô tả thay đổi

<!-- Tóm tắt ngắn gọn mục đích của PR và những gì đã thay đổi -->

## Loại thay đổi

- [ ] `feat`: Tính năng mới
- [ ] `fix`: Sửa lỗi
- [ ] `refactor`: Tái cấu trúc code
- [ ] `docs`: Cập nhật tài liệu
- [ ] `chore`: Cấu hình / bảo trì

## Kiểm tra trước khi gửi review

- [ ] Đã chạy `npm run type-check` (`mypy src`) không lỗi
- [ ] Đã chạy `npm run lint` (`ruff check src scripts`) không lỗi
- [ ] Đã chạy thử `npm run dev` và kiểm tra giao diện trên trình duyệt
- [ ] Tuân thủ kiến trúc Feature-Based (`src/features/`), Pydantic v2 và `httpx.AsyncClient`
