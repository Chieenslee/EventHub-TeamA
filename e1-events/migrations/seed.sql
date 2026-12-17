-- Dữ liệu mẫu khởi tạo khớp với hợp đồng OpenAPI v1.0.0 của Nhóm E1
INSERT INTO events (id, name, capacity, remaining_seats, start_time, location, status)
VALUES
    ('evt-1', 'Phiên khai mạc EventHub', 100, 42, '2026-12-20T08:00:00+07:00', 'Hội trường lớn GD1', 'OPEN'),
    ('evt-2', 'Workshop REST API', 50, 12, '2026-12-20T13:30:00+07:00', 'Phòng Lab 302', 'OPEN')
ON CONFLICT (id) DO NOTHING;
