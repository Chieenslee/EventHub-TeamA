# Bảng địa chỉ dịch vụ – Đội A (EventHub)

> Quy định an toàn: KHÔNG ghi mật khẩu Radmin VPN, token hoặc thông tin cá nhân thật vào tệp này.

| Nhóm | Dịch vụ | Người phụ trách | Cổng Local | Radmin IP / Mock | URL Cloud | Hợp đồng OpenAPI |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **E1** | Sự kiện (`e1-events`) | Lê Trọng Chiến | `8001` | `http://26.154.12.113:4010` *(Prism)* | *(cập nhật sau deploy)* | [openapi.yaml](e1-events/openapi.yaml) |
| **E2** | Người dự (`e2-attendees`) | *(Nhóm E2 điền)* | `8002` | `http://<IP_E2>:4010` | *(cập nhật sau deploy)* | `contracts/e2-attendees/openapi.yaml` |
| **E3** | Đăng ký (`e3-registrations`) | *(Nhóm E3 điền)* | `8003` | `http://<IP_E3>:4010` | *(cập nhật sau deploy)* | `contracts/e3-registrations/openapi.yaml` |
| **E4** | Vé & Điểm danh (`e4-tickets`) | *(Nhóm E4 điền)* | `8004` | `http://<IP_E4>:4010` | *(cập nhật sau deploy)* | `contracts/e4-tickets/openapi.yaml` |
| **E5** | Giao diện (`e5-frontend`) | *(Nhóm E5 điền)* | `3000` | `http://<IP_E5>:3000` | *(cập nhật sau deploy)* | — |
