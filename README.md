# EventHub – Đội A (FIT4110 · CNTT 18-10)

Kho mã nguồn chung của **Đội A – EventHub** gồm 5 dịch vụ độc lập theo nguyên tắc **Database per Service** (mỗi dịch vụ BE sở hữu CSDL riêng, các nhóm chỉ giao tiếp qua HTTP API).

> **Đăng ký vào repo (21 thành viên E1–E5):** bấm vào [link điền form đăng ký thành viên](https://github.com/Chieenslee/EventHub-TeamA/issues/new?template=dang-ky-thanh-vien.yml) hoặc xem danh sách tại [Issue #1](https://github.com/Chieenslee/EventHub-TeamA/issues/1).

## 1. Cấu trúc thư mục & Phân quyền

| Thư mục | Nhóm phụ trách | Vai trò | Cổng mặc định |
| :--- | :--- | :--- | :---: |
| `e1-events/` | **Nhóm E1** | Dịch vụ Sự kiện (Provider BE) | `8001` |
| `e2-attendees/` | **Nhóm E2** | Dịch vụ Người dự (BE) | `8002` |
| `e3-registrations/` | **Nhóm E3** | Dịch vụ Đăng ký (BE) | `8003` |
| `e4-tickets/` | **Nhóm E4** | Dịch vụ Vé & Điểm danh (BE) | `8004` |
| `e5-frontend/` | **Nhóm E5** | Giao diện Màn hình EventHub (FE) | `3000` |
| `contracts/` | **Cả đội** | Hợp đồng `openapi.yaml` & `SERVICES.md` | — |

- Quy tắc **`.github/CODEOWNERS`**: khi bật *Branch Protection* + *Require review from Code Owners* trên nhánh `main`, Pull Request đụng vào thư mục nhóm nào bắt buộc phải có trưởng nhóm đó (hoặc chủ repo `@Chieenslee`) duyệt mới được merge.

## 2. Quy trình Git làm việc song song

1. **Không push trực tiếp lên `main`**. Nhánh `main` dùng để demo/deploy; nhánh `dev` dùng để ghép thử.
2. Tạo nhánh mới theo nhóm và mã ticket trước khi sửa code:
   ```bash
   git checkout dev
   git pull origin dev
   git checkout -b feat/E1-01-events-api
   ```
3. Chỉ sửa các tệp trong thư mục của nhóm mình, chạy test qua hết rồi mở **Pull Request** vào `dev` hoặc `main`.
4. **Không commit `.env`**. Sao chép `.env.example` thành `.env` trên máy cá nhân để điền chuỗi kết nối DB.

## 3. Hướng dẫn chạy từng dịch vụ

Mỗi nhóm tự quản lý code, cách cài đặt và lệnh chạy dịch vụ trong thư mục riêng của mình (xem bảng địa chỉ & cổng kết nối chung tại [`contracts/SERVICES.md`](contracts/SERVICES.md)):

| Nhóm | Thư mục & Hướng dẫn | Cổng mặc định | Tình trạng |
| :--- | :--- | :---: | :--- |
| **E1 – Sự kiện** | [`e1-events/README.md`](e1-events/README.md) | `8001` | Đã có khung FastAPI + test |
| **E2 – Người dự** | [`e2-attendees/README.md`](e2-attendees/README.md) | `8002` | Chờ nhóm E2 đẩy code |
| **E3 – Đăng ký** | [`e3-registrations/README.md`](e3-registrations/README.md) | `8003` | Chờ nhóm E3 đẩy code |
| **E4 – Vé & Điểm danh** | [`e4-tickets/README.md`](e4-tickets/README.md) | `8004` | Chờ nhóm E4 đẩy code |
| **E5 – Màn hình FE** | [`e5-frontend/README.md`](e5-frontend/README.md) | `3000` | Chờ nhóm E5 đẩy code |

> Khi nhóm nào đẩy hợp đồng `openapi.yaml` lên `contracts/<tên-dịch-vụ>/` hoặc mở mock server, hãy cập nhật đường dẫn trong [`contracts/SERVICES.md`](contracts/SERVICES.md) để các nhóm còn lại tra cứu và gọi chéo.
