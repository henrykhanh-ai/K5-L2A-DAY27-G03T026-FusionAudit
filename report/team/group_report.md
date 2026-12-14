# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: G03T026
- Nhánh thực hiện: B
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`. Sáu ngưỡng chính và con số làm căn cứ: `calib_deg` 0.5° (residual track p95 4.89 px, max 8.5 px < 9 px), `moving_px` 5.5 px (nhiễu chạy−đỗ cao nhất 4.48 px, đoạn lỗi thấp nhất 6.28 px), `moving_speed_ms` 3.0 (25 track đỗ ≤ 0.75 m/s, 16 track chạy ≥ 6.77 m/s), `size_cv` 0.05 (38/41 track = 0, t3 = 0.1111), `yaw_jump_deg` 90 (40/41 track = 0°, t2 = 180°), `v_max_car_ms` 30 (bước thật max 14.07 m/s, lỗi 84 m/s).
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`. Precision seq01–04: **8/8** (đúng/đã xem). Hai nhánh B thêm luật `point_drop` và `ground_gap` đều 0 cờ.
- Calibration hay đồng bộ (trung vị xe đỗ / xe chạy): seq01 cam03 f8–19 đỗ 1.4→18.7 px, chạy 2.9→20.5 px → **calibration**; seq03 cam05 đỗ 1.9 px, chạy 12.5 px → **đồng bộ**, lỗi kéo dài **f0–19** dù cờ chỉ báo f0–9 (cờ phủ 10/20 frame).
- Quỹ lượt mở ảnh đã dùng: `30 / 30` lượt (seq01 7 · seq02 3 · seq03 9 · seq04 3 · seq05 8; chi tiết trong `ket-qua/audit_log.csv`). Một lượt seq01 ghi "không hợp lệ" (task CVAT 70 tạo trên bản 2.83 thiếu calibration) vẫn tính vào quỹ.

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27` (ngưỡng không đổi):

- `calib_step` cam01 f12–19, 0.75°: xe đỗ 2.3→13.4 px, xe chạy 2.1→12.4 px cùng dời → **calibration**. P1 mở ảnh: xe đỗ t2 và xe chạy t7 cùng lệch trái.
- `implied_speed` t3 (95 m/s) và t8 (91 m/s), f14–15: t3 và t8 đổi ID cho nhau tại f15 → **lỗi nhãn (LBL)**.
- Precision hold-out **3/3** chính thức (`checked/correct` = `yes/yes` cho cả 3 cờ trong `flags_holdout.csv`, khớp 8 lượt seq05 của P1 trong nhật ký). Chưa tính recall vì nhóm không kiểm kê độc lập mọi lỗi; cam03 và cam05 chưa được xem ảnh cho calib/sync (quỹ đã hết).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`): 15 camera × sequence = **8 Release, 7 Rework, 0 Hold**.

| Đơn vị | Quyết định | Điều kiện |
| --- | --- | --- |
| seq01 cam03 từ f8 | Rework (SNS) | chỉnh lại calibration, chạy lại `calib_step` |
| seq05 cam01 từ f12 | Rework (SNS) | chỉnh lại calibration, chạy lại `calib_step` |
| seq03 cam05 f0–19 | Rework (SNS) | đồng bộ lại timestamp, chạy lại `moving_only` |
| seq03 cam01: t2 f6–9, t4/t6 f12 | Rework (LBL) | sửa yaw t2; gán lại ID t4/t6 |
| seq01 cam01: t3 f10–19 | Rework (LBL) | sửa chiều dài t3 (+25%) |
| seq04 cam01, cam05: t5, t90 | Rework (LBL) | sửa l t5 → khoảng 4.8 m; xóa t90 f4–11 |
| seq05 t3/t8 f15 | Rework (LBL) | gán lại ID t3/t8 (ghi ở cấp track) |
| 8 camera còn lại (seq02, seq01 cam05, seq03 cam03, seq04 cam03, seq05 cam03/cam05) | Release | mở lại nếu có cờ mới; phần lớn Release theo số đo, chưa mở ảnh |

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Không làm phần cộng điểm Xưởng tính năng CVAT.
- Giới hạn chung: nhiều quyết định Release dựa trên số đo, không có lượt mở ảnh; recall không có mẫu số.
