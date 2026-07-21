# zjm_api — Zalo Api New

Copyright (c) Minh Hoang 2026
Version: 1.0.0
Author: Lương Minh Hoàng (Akai)
Contact: 0345982534

## Giới thiệu

`zjm_api` là bản hợp nhất từ 4 thư viện Zalo tự động hoá trước đó
(`zlapi` → `zjr_api` → `rjp_api` → `jzm_api`), giữ lại toàn bộ tính năng đầy
đủ nhất trong dòng lịch sử này (~120+ hàm nghiệp vụ: gửi tin, gọi thoại,
quản lý nhóm, quản lý hội thoại ẩn, link, reminder, to-do, quick message...).

## Khác biệt so với jzm_api (bản gộp trước)

Theo yêu cầu, **đã gỡ bỏ toàn bộ cơ chế chống crash / giới hạn luồng** được
thêm ở bản `rjp_api`/`jzm_api`:

- Bỏ `_WsRateLimiter` (rate-limit frame websocket theo sliding window).
- Bỏ `submit_task` + semaphore giới hạn số callback đồng thời (backpressure).
- Bỏ `_PoolCompat`.
- `pool` quay lại `ThreadPoolExecutor(max_workers=9999)` — không giới hạn số
  luồng xử lý, không throttle tốc độ nhận frame.

Lưu ý: điều này đồng nghĩa client sẽ xử lý sự kiện/tin nhắn nhanh và không bị
làm chậm nhân tạo, nhưng cũng **không còn được bảo vệ khỏi tình trạng tràn bộ
nhớ / crash khi lượng tin nhắn hoặc frame đổ về quá lớn** — bạn tự cân nhắc
rủi ro này khi chạy production ở quy mô lớn.

## Cài đặt

```bash
pip install -e .
```

## Sử dụng

```python
from zjm_api import ZaloAPI

client = ZaloAPI(phone="0xxxxxxxxx", password="...", imei="...")
```

## Lưu ý

Đây vẫn là thư viện **không chính thức**, dựa trên các endpoint riêng của
Zalo web/app. Zalo có thể thay đổi API bất cứ lúc nào khiến thư viện ngừng
hoạt động, và việc tự động hoá tài khoản cá nhân có thể vi phạm điều khoản
dịch vụ của Zalo. Cân nhắc rủi ro trước khi dùng cho mục đích thương mại.
