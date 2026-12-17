## Mô tả thay đổi
- Nhóm thực hiện: `E1` / `E2` / `E3` / `E4` / `E5`
- Ticket liên quan (VD: `E1-01`): 
- Tóm tắt nội dung thay đổi:

## Danh sách kiểm tra trước khi tạo Pull Request
- [ ] Chỉ sửa các tệp nằm trong thư mục của nhóm mình (không chạm vào thư mục nhóm khác).
- [ ] Không commit tệp `.env`, mật khẩu Radmin VPN, token hoặc thông tin cá nhân thật.
- [ ] Đã chạy kiểm thử tự động (`pytest` / test script) trên máy và đạt 100%.
- [ ] Nếu thay đổi API, đã cập nhật lại `contracts/<dịch-vụ>/openapi.yaml` và thông báo cho nhóm tiêu thụ.
