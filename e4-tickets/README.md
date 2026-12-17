# Dịch vụ Vé & Điểm danh – Nhóm E4 (`e4-tickets`)

- **Cổng mặc định:** `8004`
- **Vai trò:** Phát hành vé / mã QR và ghi nhận điểm danh check-in tại sự kiện (CSDL riêng của E4).
- **Phụ thuộc API:** Gọi API của `E3` (kiểm tra đăng ký hợp lệ) và `E2` (thông tin người dự).
- **Quy tắc Git:** Nhóm E4 chỉ chỉnh sửa các tệp trong thư mục `e4-tickets/` (và `contracts/e4-tickets/`).
