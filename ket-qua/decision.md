# Quyết định bàn giao · Day 27 · G03T026

> Trạng thái 14/12: nghiệm thu theo `check_report.md` (`024bd7e`). `qc6.csv`: 8 Release, 7 Rework, 0 Hold; 11 cờ đúng, 0 sai. Precision seq01–04 **8/8**, hold-out seq05 **3/3** (hai tập tính riêng). Quỹ mở ảnh 30/30. P1 xác nhận hai cờ t3/t8 đếm một lần tại cam05: cam05 Release phần calib/sync, nhãn t3/t8 vẫn Rework cấp track.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 từ frame 8 | Rework (SNS) | góc 1.10° ở f8–19 (ngưỡng 0.5°); xe đỗ 1.4 → 18.7 px, xe chạy 2.9 → 20.5 px; P1 quan sát f5 t2 khớp, f17 t2 (đỗ) và t9 (chạy) cùng lệch trái | Kiểm và chỉnh lại calibration cam03 từ f8, chạy lại calib_step. Không sửa cuboid 3D |
| 01 | track 3, f10–19 (cam01) | Rework (LBL) | chiều dài lệch +25% so 3 frame đầu (cổng 10%); f9 khung vừa thân xe, f15 khung dài hơn ~10–15%; đối chứng t1 f9 khớp | Chỉ sửa t3 f10–19; calib cam01 không lỗi. +25% là mức bất thường phát hiện được, không phải yêu cầu tăng chiều dài khi sửa |
| 01 | cam05 | Release | góc max 0.21°; chạy−đỗ max 2.4 px (ngưỡng 5.5) | — |
| 02 | cam01, cam03, cam05 | Release (theo số đo, P1 chốt) | 0 cờ; góc max 0.18 / 0.21 / 0.24° (ngưỡng 0.5°); chạy−đỗ max 2.3 / 4.5 / 4.3 px (ngưỡng 5.5); 3 lượt f1 (cam03 t7, t2; cam05 t1) khung khớp | cam01 chưa mở ảnh; mở lại nếu có cờ hoặc ảnh cho thấy lệch |
| 03 | cam05, f0–19 | Rework (SNS) | chạy−đỗ 9.7 px ở f0–9 (ngưỡng 5.5); xe đỗ 1.9 px, xe chạy 12.5 px; P3: t7 f2 tụt sau xe, t3 đỗ khớp, t8 f12 và t7 f18 còn tụt | Đồng bộ lại timestamp cam05 f0–19, chạy lại moving_only. Không sửa cuboid 3D vì lỗi này |
| 03 | track 2, f6–9 | Rework (LBL) | hướng nhảy 180° (ngưỡng 90°); P3: f7 mũi box quay ngược so với f5, về lại ở f10 | Sửa yaw t2 f6–9, chạy lại yaw_flip |
| 03 | track 4, track 6, f11–12 | Rework (LBL) | tốc độ bước 84 m/s (ngưỡng 30); P3: ở f12 t4 và t6 đổi xe cho nhau | Gán lại ID t4/t6, kiểm các frame sau, chạy lại implied_speed |
| 03 | cam03 | Release (theo số đo, P1 chốt) | 0 cờ camera; góc max 0.15°; chạy−đỗ max 2.2 px (ngưỡng 5.5); 0 lượt mở ảnh | Chỉ cho calib/sync cam03; nhãn t2, t4, t6 vẫn Rework ở cấp track |
| 04 | track 5, f0–19 | Rework (LBL) | cuboid dài 9.50 m, cụm điểm LiDAR 4.77 m | Đề xuất sửa l 9.50 → khoảng 4.8 m, chạy lại size_plausible |
| 04 | track 90, f4–11 | Rework (LBL) | 0 điểm trong cuboid ở 8/8 frame; ảnh cam01 f4 và cam05 f8 không có xe | Đề xuất xoá cuboid t90 f4–11, chạy lại no_support |
| 04 | cam03 | Release (theo số đo) | xe đỗ 1.8 px, xe chạy 2.9 px, chênh 1.1 px (ngưỡng 5.5); góc max 0.18° (ngưỡng 0.5°) | Không mở ảnh vì không có cờ nào ở cam03 |
| 05 | cam01 từ frame 12 | Rework (SNS): **sửa calibration** | calib_step f12–19 0.75°, góc max theo frame 0.83° (ngưỡng 0.5°); xe đỗ 2.3 → 13.4 px, xe chạy 2.1 → 12.4 px | Kiểm và chỉnh lại calibration cam01 từ f12, chạy lại calib_step. Không sửa cuboid vì lỗi này |
| 05 | track 3 và track 8, tại f15 (cam01, cam03, cam05) | Rework (LBL): **sửa annotation** | implied_speed f14–15: t3 95 m/s, t8 91 m/s (ngưỡng 30); đến f14 t3 ở (18.9, −6.0), t8 ở (14.3, 1.8), từ f15 đổi chỗ; một lỗi nhãn, không đếm theo số camera | Gán lại ID t3/t8 từ f15, chạy lại implied_speed |
| 05 | cam03 | Release (theo số đo, P1 chốt) | xe đỗ 2.3 px, xe chạy 2.6 px; chạy−đỗ max theo frame 1.6 px (ngưỡng 5.5); góc max 0.24° | Chỉ cho calib/sync cam03. Nhãn t3/t8 **chưa sạch**: xem dòng track |
| 05 | cam05 | Release (theo số đo, P1 chốt) | xe đỗ 2.2 px, xe chạy 2.1 px; chạy−đỗ max theo frame 1.9 px (ngưỡng 5.5); góc max 0.24° | Chỉ cho calib/sync cam05. Nhãn t3/t8 **chưa sạch**: xem dòng track |

## Hold-out `sequence_05`

- **Quy trình:** P1 chạy `fusion_checks_l2.py` một lần sau tag `lock-d27` (theo `check_report.md`; repo không tự chứng minh được số lần chạy). Ngưỡng, luật và script không đổi sau tag.
- **Kết quả:** `flags_holdout.csv` có 3 cờ: calib_step cam01 f12–19, implied_speed t3 và t8 f14–15.
- **Lượt mở ảnh (8, P1, ghi trong `audit_log.csv`):** cam01 f15 xe đỗ t2 và xe chạy t7 cùng lệch trái, f11 khớp; t3/t8: f14 cam03 khung t8 và f15 cam03 khung t3 ôm cùng một xe; f15 cam05 t8 nằm chỗ xe đỗ t3 ôm ở f14.
- **Precision hold-out:** **3/3** theo `checked/correct` của P2, khớp nhật ký. Không gộp với seq01–04.
- **Phạm vi nhìn thấy t3/t8:** t3 ở cam01, cam05 suốt sequence và cam03 từ f15; t8 ở cam01, cam05 và cam03 đến f14.
- **Nguồn số đo:** bảng seq05 trong `check_report.md` (`park_vs_move.py`, ngưỡng tại tag; px là trung vị). Máy P4 không có dữ liệu seq05 nên P4 **chưa tái lập** các số này.
- **Hạn chế:** quỹ đã hết nên không mở thêm được ảnh; cam03, cam05 chưa được xem ảnh cho calib/sync; precision trên 3 cờ không cho biết lỗi nào bị bỏ sót.

## Precision seq01–04 (từ `checked/correct`, khớp `audit_log.csv`)

calib_step 1/1 · moving_only 1/1 · size_plausible 1/1 · size_drift 1/1 · yaw_flip 1/1 · implied_speed 2/2 · no_support 1/1 · tổng **8/8**. point_drop, ground_gap: 0 cờ. Đây là đúng/đã xem trên cờ, không phải tỉ lệ lỗi bắt được.

## Nguồn bằng chứng theo sequence

| Sequence | Số đo | Cờ | Quan sát ảnh (`audit_log.csv`) | P4 tự kiểm lại |
| --- | --- | --- | --- | --- |
| 01 | `xe_do_xe_chay.csv`, `track_health_01.csv` | `flags_01.csv` | 7 lượt, P1 (1 lượt không hợp lệ, vẫn tính) | khớp CSV; không có dữ liệu gốc |
| 02 | `xe_do_xe_chay.csv`, `check_report.md` | `flags_02.csv` (0 cờ) | 3 lượt đối chứng, P2 | khớp CSV; không có dữ liệu gốc |
| 03 | `xe_do_xe_chay.csv`, `track_health_03.csv` | `flags_03.csv` | 9 lượt, P3 | khớp CSV; không có dữ liệu gốc |
| 04 | `xe_do_xe_chay.csv`, `track_health_04.csv`, LiDAR | `flags_04.csv` | 3 lượt, P4 | tái lập từ dữ liệu gốc |
| 05 | bảng hold-out trong `check_report.md` | `flags_holdout.csv` | 8 lượt, P1 | chỉ đối chiếu văn bản; không có dữ liệu gốc |

Cách tính: góc = độ lệch hiệu chuẩn lớn nhất theo frame (ngưỡng 0.5°); px = khoảng cách tâm cuboid chiếu ↔ detection 2D, đỗ/chạy chia theo 3.0 m/s; chạy−đỗ ngưỡng 5.5 px. Ngưỡng ở `thresholds.yaml`. Quỹ mở ảnh: 30/30 dòng nhật ký, còn 0 (22 ảnh khác nhau; nhóm tính theo dòng), nhiều nhất 3 lượt/track và 9 lượt/sequence.

## Cách đọc

- **Release:** đủ điều kiện sử dụng (số đo trong ngưỡng, lượt mở ảnh không thấy lỗi). "Theo số đo" nghĩa là chưa ai xem ảnh.
- **Rework:** đã xác định vấn đề và phạm vi cần sửa. Đây là đề xuất; Lab Audit không sửa annotation.
- **Hold:** chưa đủ bằng chứng để quyết định.
- **seq03:** cam01 ghi Rework vì lỗi nhãn t2, t4, t6 được xác nhận trên ảnh cam01; cam05 ghi Rework vì lỗi đồng bộ của chính camera này.
- **LBL:** lỗi nhãn. **SNS:** lỗi cảm biến (calibration/đồng bộ).
- **seq04:** lỗi nằm ở hai track t5 và t90, không phải lỗi của camera. Dòng cam01 và cam05 trong `qc6.csv` ghi Rework vì hai cuboid này chiếu vào ảnh của chúng; không yêu cầu hiệu chuẩn camera, không sửa toàn sequence. cam01: góc max 0.24°, chạy−đỗ max 4.0 px; cam05: 0.25°, 2.9 px.

## Bằng chứng của seq04: nguồn, phạm vi, cách tính

| Nội dung | Loại bằng chứng | Nguồn | Phạm vi và cách tính | Giới hạn |
| --- | --- | --- | --- | --- |
| 2 cờ t5, t90 | cờ hệ thống | `flags_04.csv` | size_plausible (dài ngoài 3.0–6.0 m), no_support (< 10 điểm liền ≥ 3 frame) | cờ chưa phải lỗi |
| t5: cụm điểm 4.77 m | đo định lượng | `data/sequence_04/lidar` | điểm trong cuboid, cao hơn đáy 0.15 m; max − min theo trục dài; f0–19 | chỉ thấy bề mặt LiDAR quét được |
| t5: khoảng trống trong cuboid | đo định lượng | như trên | đầu (phía yaw của cuboid) 2.32–2.42 m; đuôi 2.31–2.41 m | hướng đầu xe lấy theo yaw của nhãn |
| t5: ảnh cam01 f0 | quan sát trực quan (P4) | checklist P4 bản (2) | 1 frame; xe bị che một phần, nhìn dọc thân xe | ảnh không đo được chiều dài; chắc chắn riêng ảnh: vừa, gộp LiDAR: cao |
| t90: 0 điểm | đo định lượng | lidar f4–11 | 0 điểm trên mặt đất trong cuboid, mặt đất bên dưới vẫn có điểm; cả frame không có điểm cao hơn mặt đất nằm ngoài cuboid đã gán | — |
| t90: không có xe trên ảnh | quan sát trực quan (P4) | checklist P4 bản (2) | cam01 f4, cam05 f8 (2 lượt, 1 cờ) | 2/8 frame được xem ảnh |
| Nguyên nhân | nghi ngờ, chưa chứng minh | — | t5: nhập sai chiều dài; t90: nhãn ma | bằng chứng cho thấy cuboid sai, không cho biết vì sao phát sinh |

Quy tắc đếm cờ trong `qc6.csv` (P1): mỗi cờ đếm một lần; cờ camera tính vào camera của cờ; cờ track tính vào camera của lượt mở đầu tiên theo `audit_log.csv`; cờ chưa mở hoặc chưa điền `checked/correct` không tính. Vì vậy số cờ seq05 còn để trống. Ngưỡng không đổi, kết quả `sequence_05` không dùng để chỉnh ngưỡng.
