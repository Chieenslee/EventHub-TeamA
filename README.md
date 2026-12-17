# EventHub – Đội A (FIT4110 · CNTT 18-10)

Kho mã nguồn chung của **Đội A – EventHub** gồm 5 dịch vụ độc lập theo nguyên tắc **Database per Service** (mỗi dịch vụ BE sở hữu CSDL riêng, các nhóm chỉ giao tiếp qua HTTP API).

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

## 3. Chạy nhanh dịch vụ E1 (Python FastAPI)

```bash
cd e1-events
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

Chạy kiểm thử tự động:
```bash
cd e1-events
pytest -v
```
