-- Migration 001: Khởi tạo bảng events cho dịch vụ E1 (Database per Service)
CREATE TABLE IF NOT EXISTS events (
    id VARCHAR(32) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    capacity INTEGER NOT NULL CHECK (capacity >= 1 AND capacity <= 10000),
    remaining_seats INTEGER NOT NULL CHECK (remaining_seats >= 0),
    start_time TIMESTAMPTZ NOT NULL,
    location VARCHAR(200) NOT NULL DEFAULT '',
    status VARCHAR(16) NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'CLOSED')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
