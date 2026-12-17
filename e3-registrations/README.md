# Dịch vụ Đăng ký – Nhóm E3 (`e3-registrations`)

- **Cổng mặc định:** `8003`
- **Vai trò:** Tiếp nhận và quản lý lượt đăng ký tham gia sự kiện (CSDL riêng của E3).
- **Phụ thuộc API:** Gọi API của `E1` (`GET /v1/events/{id}`) để kiểm tra sự kiện còn chỗ và trạng thái `OPEN`, gọi `E2` để xác thực người dự.
- **Quy tắc Git:** Nhóm E3 chỉ chỉnh sửa các tệp trong thư mục `e3-registrations/` (và `contracts/e3-registrations/`).
