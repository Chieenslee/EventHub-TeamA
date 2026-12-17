# Dịch vụ Sự kiện – Nhóm E1 (`e1-events`)

- **Công nghệ:** Python + FastAPI (tự sinh tài liệu Swagger tại `/docs` và khớp hợp đồng `../contracts/e1-events/openapi.yaml`).
- **Cổng mặc định:** `8001`
- **Thành viên:** Lê Trọng Chiến (`1871020089`), Đặng Việt Anh (`1871020683`), Nguyễn Hữu Dũng (`1871020172`), Kiều Văn Nam (`1871020416`).

## Chạy dịch vụ trên máy cá nhân

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

## Chạy kiểm thử tự động

```bash
pytest -v
```
