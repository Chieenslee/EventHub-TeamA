"""Dịch vụ Sự kiện (Nhóm E1) — Đội A · EventHub (FIT4110).

Triển khai chuẩn hợp đồng contracts/e1-events/openapi.yaml (OpenAPI 3.0.3).
"""
import os
import threading
import uuid
from typing import Any, Dict, Optional

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI(
    title="EventHub - Dịch vụ Sự kiện (E1)",
    version="1.0.0",
    description="API quản lý sự kiện của Nhóm E1 thuộc Đội A - EventHub.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = os.getenv("DATABASE_URL", "")
LOCK = threading.Lock()

INITIAL_EVENTS: Dict[str, Dict[str, Any]] = {
    "evt-1": {
        "id": "evt-1",
        "name": "Phiên khai mạc EventHub",
        "capacity": 100,
        "remainingSeats": 42,
        "startTime": "2026-12-20T08:00:00+07:00",
        "location": "Hội trường lớn GD1",
        "status": "OPEN",
    },
    "evt-2": {
        "id": "evt-2",
        "name": "Workshop REST API",
        "capacity": 50,
        "remainingSeats": 12,
        "startTime": "2026-12-20T13:30:00+07:00",
        "location": "Phòng Lab 302",
        "status": "OPEN",
    },
}

EVENTS_STORE: Dict[str, Dict[str, Any]] = {k: dict(v) for k, v in INITIAL_EVENTS.items()}


def reset_store() -> None:
    """Khôi phục dữ liệu mẫu ban đầu (phục vụ kiểm thử tự động)."""
    with LOCK:
        EVENTS_STORE.clear()
        for k, v in INITIAL_EVENTS.items():
            EVENTS_STORE[k] = dict(v)


def _extract_request_id(request: Request) -> str:
    raw = request.headers.get("X-Request-Id", "")
    safe = "".join(ch for ch in raw if ch.isascii() and (ch.isalnum() or ch in "-_"))[:64]
    return safe or uuid.uuid4().hex[:8]


def _api_error(status_code: int, code: str, message: str, request_id: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={"code": code, "message": message, "requestId": request_id},
        headers={"X-Request-Id": request_id},
    )


@app.middleware("http")
async def attach_request_id(request: Request, call_next):
    req_id = _extract_request_id(request)
    request.state.request_id = req_id
    response: Response = await call_next(request)
    response.headers["X-Request-Id"] = req_id
    return response


@app.get("/health")
def health() -> Dict[str, str]:
    """Kiểm tra tình trạng dịch vụ E1."""
    return {"status": "ok"}


@app.get("/v1/events")
def list_events(request: Request, status: Optional[str] = None):
    """Lấy danh sách sự kiện, hỗ trợ lọc theo status=OPEN|CLOSED."""
    req_id = getattr(request.state, "request_id", uuid.uuid4().hex[:8])
    if status is not None and status not in ("OPEN", "CLOSED"):
        return _api_error(400, "INVALID_QUERY", "Giá trị status chỉ nhận OPEN hoặc CLOSED", req_id)

    with LOCK:
        items = list(EVENTS_STORE.values())
    if status is not None:
        items = [item for item in items if item["status"] == status]
    return {"items": items}


@app.post("/v1/events")
async def create_event(request: Request):
    """Tạo sự kiện mới theo EventInput (bắt buộc name và capacity)."""
    req_id = getattr(request.state, "request_id", uuid.uuid4().hex[:8])
    try:
        body = await request.json()
    except Exception:
        return _api_error(400, "INVALID_JSON", "Body phải là JSON hợp lệ", req_id)

    if not isinstance(body, dict):
        return _api_error(400, "INVALID_JSON", "Body phải là một đối tượng JSON", req_id)

    name = body.get("name")
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 100:
        return _api_error(400, "INVALID_NAME", "Trường 'name' bắt buộc, là chuỗi 1-100 ký tự", req_id)

    capacity = body.get("capacity")
    if type(capacity) is not int or not (1 <= capacity <= 10000):
        return _api_error(400, "INVALID_CAPACITY", "Trường 'capacity' bắt buộc, là số nguyên từ 1 đến 10000", req_id)

    start_time = body.get("startTime", "2026-12-20T08:30:00+07:00")
    location = body.get("location", "Chưa cập nhật")
    if not isinstance(start_time, str) or not isinstance(location, str) or len(location) > 200:
        return _api_error(400, "INVALID_PAYLOAD", "Trường 'startTime' hoặc 'location' không hợp lệ", req_id)

    with LOCK:
        new_id = f"evt-{len(EVENTS_STORE) + 1}"
        event = {
            "id": new_id,
            "name": name.strip(),
            "capacity": capacity,
            "remainingSeats": capacity,
            "startTime": start_time,
            "location": location,
            "status": "OPEN",
        }
        EVENTS_STORE[new_id] = event

    return JSONResponse(
        status_code=201,
        content=event,
        headers={"Location": f"/v1/events/{new_id}", "X-Request-Id": req_id},
    )


@app.get("/v1/events/{event_id}")
def get_event(event_id: str, request: Request):
    """Xem chi tiết sự kiện theo mã định danh."""
    req_id = getattr(request.state, "request_id", uuid.uuid4().hex[:8])
    with LOCK:
        event = EVENTS_STORE.get(event_id)
    if event is None:
        return _api_error(404, "EVENT_NOT_FOUND", f"Không tìm thấy sự kiện với id '{event_id}'", req_id)
    return event
