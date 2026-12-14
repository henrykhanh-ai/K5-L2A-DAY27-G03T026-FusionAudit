# Báo cáo cá nhân — Nguyễn Việt Quân - 2A202603035

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Quân
- MSSV: 2A202603035
- Email: quannguyenviet99@gmail.com
- Bí danh & vai trò trong nhóm: P2 — Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp), máy CVAT `sequence_02`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: không đề xuất, P1 chốt; đối chiếu `track_health_0N.csv` khớp dữ liệu trên máy
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq02 không có cờ. 3 lượt đối chứng đều khớp: f1 cam03 t7 (xe chạy 13 m/s), f1 cam03 t2 (xe đỗ), f1 cam05 t1 (xe đỗ). Box khớp hình khối, không thấy lệch → seq02 sạch, ngưỡng chưa lỏng với seq02
- Một lần đổi ý khi thấy số liệu mới: Không đổi ý
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: xe đỗ lệch thì là calibration; xe đỗ khớp mà xe chạy lệch thì là đồng bộ. Số liệu: seq01 cam03 f8–19 đỗ 1,4→18,7 px và chạy 2,9→20,5 px (calib); seq03 cam05 f0–9 đỗ 1,9 px, chạy 12,5 px (sync)
- Việc kỹ thuật khác: nâng CVAT local 2.74.1 → 2.85.0 (`upgrade_cvat.sh`, backup volume trước), dựng task seq02 (task 60, 10 track), điền `checked=yes, correct=yes` cho 8 cờ ở `flags_01/03/04.csv` sau khi đối chiếu `audit_log.csv` (commit `2e134a1`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `flags_01.csv` (2 dòng), `flags_03.csv` (4 dòng), `flags_04.csv` (2 dòng) cột `checked`/`correct`; 3 dòng seq02 (reviewer P2) trong `audit_log.csv` do P3 ghi; `flags_holdout.csv`: cả ba dòng cờ checked=yes, correct=yes.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi khả năng ở lệch đồng bộ, mã nguyên nhân SNS.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì nếu ngưỡng bị chỉnh sau khi thấy kết quả holdout thì holdout không còn là kết quả độc lập
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân: (1) hai xe bị đổi ID cho nhau; (2) cuboid của track bị đặt sai vị trí ở frame đó. Mở frame ngay trước và ngay sau bước nhảy, xem ID đó nằm trên xe nào. Nếu sau bước nhảy ID nằm khít trên một xe khác (và ID của xe kia nhảy ngược lại) thì là đổi ID. Nếu ID nằm trên chỗ trống hoặc lệch khỏi thân xe thì là cuboid đặt sai.
