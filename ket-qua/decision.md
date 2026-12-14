# Quyết định bàn giao · Day 27 · G03T026

> Trạng thái 14/12: `flags_01/03/04.csv` đã có `checked/correct` (commit `2e134a1`): 8/8 cờ đúng. Kết quả `sequence_05` là quyết định của P1; `flags_holdout.csv`, nhật ký và số đo của seq05 **chưa có trong repo**. Quyết định seq01, seq04, seq05 do P1 chốt. Hai quyết định Rework của seq03 (cam01, cam05) do P4 áp dụng điều kiện ghi sẵn, **chờ P1 xác nhận**. `qc6.csv`: 4 Release, 7 Rework, 4 Hold.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 từ frame 8 | Rework (SNS) | góc 1.10° ở f8–19 (ngưỡng 0.5°); xe đỗ 1.4 → 18.7 px, xe chạy 2.9 → 20.5 px; P1 quan sát f5 t2 khớp, f17 t2 (đỗ) và t9 (chạy) cùng lệch trái | Kiểm và chỉnh lại calibration cam03 từ f8, chạy lại calib_step. Không sửa cuboid 3D |
| 01 | track 3, f10–19 (cam01) | Rework (LBL) | chiều dài lệch +25% so 3 frame đầu (cổng 10%); f9 khung vừa thân xe, f15 khung dài hơn ~10–15%; đối chứng t1 f9 khớp | Chỉ sửa t3 f10–19; calib cam01 không lỗi. +25% là mức bất thường phát hiện được, không phải yêu cầu tăng chiều dài khi sửa |
| 01 | cam05 | Release | góc max 0.21°; chạy−đỗ max 2.4 px (ngưỡng 5.5) | — |
| 02 | cam01, cam03, cam05 | Hold | 0 cờ; góc max 0.24°; chạy−đỗ max 4.5 px (ngưỡng 5.5); 0 lượt mở ảnh | P1 chốt Release theo số đo, hoặc mở ảnh kiểm và không thấy lỗi |
| 03 | cam05, f0–19 | Rework (SNS), chờ P1 xác nhận | chạy−đỗ 9.7 px ở f0–9 (ngưỡng 5.5); xe đỗ 1.9 px, xe chạy 12.5 px; P3: t7 f2 tụt sau xe, t3 đỗ khớp, t8 f12 và t7 f18 còn tụt | Đồng bộ lại timestamp cam05 f0–19, chạy lại moving_only. Không sửa cuboid 3D vì lỗi này |
| 03 | track 2, f6–9 | Rework (LBL), chờ P1 xác nhận | hướng nhảy 180° (ngưỡng 90°); P3: f7 mũi box quay ngược so với f5, về lại ở f10 | Sửa yaw t2 f6–9, chạy lại yaw_flip |
| 03 | track 4, track 6, f11–12 | Rework (LBL), chờ P1 xác nhận | tốc độ bước 84 m/s (ngưỡng 30); P3: ở f12 t4 và t6 đổi xe cho nhau | Gán lại ID t4/t6, kiểm các frame sau, chạy lại implied_speed |
| 03 | cam03 | Hold | 0 cờ; góc max 0.15°; chạy−đỗ max 2.2 px; 0 lượt mở ảnh | P1 chốt Release theo số đo, hoặc mở ảnh kiểm và không thấy lỗi |
| 04 | track 5, f0–19 | Rework (LBL) | cuboid dài 9.50 m, cụm điểm LiDAR 4.77 m | Đề xuất sửa l 9.50 → khoảng 4.8 m, chạy lại size_plausible |
| 04 | track 90, f4–11 | Rework (LBL) | 0 điểm trong cuboid ở 8/8 frame; ảnh cam01 f4 và cam05 f8 không có xe | Đề xuất xoá cuboid t90 f4–11, chạy lại no_support |
| 04 | cam03 | Release (theo số đo) | xe đỗ 1.8 px, xe chạy 2.9 px, chênh 1.1 px (ngưỡng 5.5); góc max 0.18° (ngưỡng 0.5°) | Không mở ảnh vì không có cờ nào ở cam03 |
| 05 | cam01 từ frame 12 | Rework (SNS): **sửa calibration** | P1: lệch từ f12, xe đỗ và xe chạy lệch cùng hướng; độ lệch px/độ chưa có trong repo | Kiểm và chỉnh lại calibration cam01 từ f12, chạy lại calib_step. Không sửa cuboid vì lỗi này |
| 05 | track 3 và track 8, tại f15 | Rework (LBL): **sửa annotation** | P1: hai track đổi ID tại f15; số đo bước nhảy chưa có trong repo | Gán lại ID t3/t8, kiểm các frame sau f15, chạy lại implied_speed |
| 05 | cam03 | Release | quyết định P1; 0 số đo trong repo | Chỉ cho calib/sync của cam03; nhãn t3/t8 từ f15 vẫn phải sửa |
| 05 | cam05 | Release | quyết định P1; 0 số đo trong repo | Chỉ cho calib/sync của cam05; nhãn t3/t8 từ f15 vẫn phải sửa |

## Hold-out `sequence_05`

- **Ngưỡng:** khóa tại tag `lock-d27`; `thresholds.yaml` không đổi sau tag. Luật và script cũng không đổi sau tag.
- **Kết quả:** theo P1 như bốn dòng seq05 ở trên. Lỗi chính của cam01 là SNS; lỗi ID t3/t8 (LBL) là lỗi riêng, không được bỏ qua.
- **Precision hold-out:** — (chưa tính được: chưa có `flags_holdout.csv` và lượt seq05 trong `audit_log.csv`). Không gộp với seq01–04.
- **Hạn chế:** repo chưa có số đo, cờ hay nhật ký của seq05 nên chưa kiểm lại được; chưa biết t3/t8 chiếu vào camera nào; chưa xác nhận hold-out chỉ chạy một lần.

## Precision seq01–04 (từ `checked/correct`, khớp `audit_log.csv`)

calib_step 1/1 · moving_only 1/1 · size_plausible 1/1 · size_drift 1/1 · yaw_flip 1/1 · implied_speed 2/2 · no_support 1/1 · tổng **8/8**. point_drop, ground_gap: 0 cờ. Đây là đúng/đã xem trên cờ, không phải tỉ lệ lỗi bắt được.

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

Quy tắc đếm cờ trong `qc6.csv` (P1): mỗi cờ đếm một lần; cờ camera tính vào camera của cờ; cờ track tính vào camera của lượt mở đầu tiên theo `audit_log.csv`; cờ chưa mở không tính. Ngưỡng không đổi. `sequence_05` chưa chạy, chưa dùng để chỉnh ngưỡng.
