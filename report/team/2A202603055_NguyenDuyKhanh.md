# Báo cáo cá nhân — NguyenDuyKhanh-2A202603055

## 1. Thông tin thành viên

- Họ tên: Nguyễn Duy Khánh
- MSSV: 2A202603055
- Email: 26ai.khanhnd5@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P1, trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố), chủ repo; xem `sequence_01` và hold-out `sequence_05` trên CVAT

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: giữ `calib_deg` 0.5° theo đề; duyệt `moving_px` 5.5 px: chênh trung vị chạy − đỗ theo từng cặp camera × frame ngoài đoạn lỗi cao nhất 4.48 px, đoạn lỗi seq03 cam05 f0–9 thấp nhất 6.28 px (đối chiếu `track_health`: t10 seq03 chạy 6.6 px) → 5.5 nằm giữa, thay cho 6.0 px vốn chỉ cách đoạn lỗi 0.28 px. Căn cứ ghi ở dòng `# lý do:` của từng ngưỡng trong `thresholds.yaml`; khóa ở tag `lock-d27` trước khi chạy seq05.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_05` f15 cam01, cờ `calib_step` 0.75° từ f12 — **đúng**. Đối chứng f11 xe đỗ t2 khớp; ở f15 cả xe đỗ t2 và xe chạy t7 đều lộ màu xe ở mép phải, tức khung cùng lệch trái, khớp số đo xe đỗ 2.3 → 13.4 px và xe chạy 2.1 → 12.4 px.
- Một lần đổi ý khi thấy số liệu mới: ở seq05, lượt f15 cam03 t3 tôi thấy khung t3 ôm một xe trông giống xe đỗ, nhưng ở cam03 không có khung t3 trước f15 để so — nên ghi lượt đó là "chưa kết luận" thay vì xác nhận cờ. Dùng lượt cuối của quỹ mở t8 ở f14 cùng camera: khung t8 f14 và khung t3 f15 ôm cùng một chiếc xe (theo nhãn là xe chạy t8, 6.18 m/s) → chốt đổi ID t3/t8. Trước đó ở seq01 cũng đổi lượt xem từ t4/t7 sang t2/t9 vì t4/t7 bị xe khác che 85–97% ở cam03.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so xe đỗ với xe chạy trong cùng một ảnh. Lệch calibration làm cả hai dời như nhau, cùng hướng; lệch đồng bộ chỉ làm xe chạy lệch, xe đỗ vẫn khớp.

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`: duyệt ngưỡng, khóa ở tag `lock-d27` (commit `b521d93`).
- `TEAM.md`: T1 ba nhãn chung seq01 (commit `74eb21f`); TEAM, ngưỡng đã duyệt, `flags_01..04.csv` (commit `028bb29`).
- `ket-qua/audit_log.csv`: 15 lượt reviewer `P1` (P3 ghi) — seq01 7 lượt (gồm 1 lượt task 70 không hợp lệ), seq05 8 lượt.
- `ket-qua/check_report.md`: precision seq01–04 8/8 (commit `b521d93`); hold-out seq05 và số đo từng camera (commit `e0ef356`); chốt precision hold-out 3/3, đối soát 30/30 (commit `024bd7e`).
- `ket-qua/flags_holdout.csv`: chạy `sequence_05` đúng một lần sau tag, 3 cờ (commit `e0ef356`).
- `ket-qua/mo_anh_de_xuat.csv`: dòng 21–28 (seq05) và đổi lượt 2–3 sang t2/t9 (commit `74eb21f`, `e0ef356`).
- Quyết định cuối cho `qc6.csv` / `decision.md` (P4 ghi): 8 Release, 7 Rework, 0 Hold.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng ở **đồng bộ thời gian (SNS)**: timestamp camera lệch so với LiDAR, nên xe chạy đã đi tiếp trong khoảng lệch còn xe đỗ đứng yên vẫn khớp. Nếu là calibration thì xe đỗ cũng lệch như nhau. Ví dụ trong nhóm: seq03 cam05 f2, khung xe chạy t7 tụt sau thân xe trong khi khung xe đỗ t3 cùng ảnh khớp; sửa bằng đồng bộ lại timestamp, không sửa cuboid.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để ngưỡng không bị chỉnh theo đáp án. Nếu nhìn kết quả seq05 rồi mới sửa ngưỡng thì precision trên hold-out chỉ đo việc mình khớp ngưỡng vào dữ liệu đó, không còn cho biết bộ kiểm cờ có tổng quát sang dữ liệu mới không. Nhóm gắn tag `lock-d27` rồi mới chạy seq05 đúng một lần, `thresholds.yaml` sau tag không đổi; kết quả 3/3 vì vậy mới là con số trung thực.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) **Lỗi nhãn đổi ID**: hai track tráo ID giữa hai frame nên vị trí một track nhảy xa, tốc độ suy ra vô lý. (2) **Cuboid đặt lệch ở một frame**: cùng một xe nhưng cuboid frame đó bị đặt sai chỗ. Một lượt để phân biệt: mở frame ngay trước bước nhảy trên cùng camera với lượt đã xem sau bước nhảy, xem khung có ôm cùng một chiếc xe không — nếu là xe khác (hoặc khung của track khác ôm chính xe đó) là đổi ID; nếu cùng xe mà khung lệch khỏi thân xe là cuboid đặt sai. Ở seq05 tôi đã có lượt t3 f15 cam03, chỉ mở thêm t8 f14 cam03: hai khung ôm cùng một chiếc xe → đổi ID t3/t8.
