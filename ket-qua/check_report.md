# Bảng đúng/sai của bộ kiểm tra · Day 27 · G03T026 (nhánh B)

> Nguồn cột "Đã xem / Đúng / Sai": `ket-qua/audit_log.csv` (30/30 lượt tính vào quỹ, P3 ghi, commit `ff5c42e`; 29 lượt xem trên CVAT 2.85 và 1 lượt seq01 ở task 70 bản 2.83 ghi "không hợp lệ", không dùng làm bằng chứng). Agent chỉ đếm, không tự kết luận nhìn ảnh. Một cờ tính "đã xem" khi có ít nhất một lượt nhìn đúng track/camera trong đoạn cờ. Hai cột `checked/correct` trong `flags_01..04.csv` do P2 điền theo cùng nhật ký này, đã điền ở commit `2e134a1` (8 cờ `yes`/`yes`); số trong bảng khớp cả nhật ký lẫn các tệp cờ (hai cờ `implied_speed` t4, t6 tính riêng).

Ngưỡng: `ket-qua/thresholds.yaml` (P1 duyệt 2026-12-14). Lệnh:
`python scripts/fusion_checks_l2.py --seq data/sequence_0N --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_0N.csv`

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 f8–19, 1.10°; P1 f17: xe đỗ t2 và xe chạy t9 cùng lệch trái |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 f0–9, chạy−đỗ 9.7 px; P3: lỗi thật kéo dài f0–19 (cờ thiếu đoạn f10–19) |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | t5 l=9.50 m; cụm điểm LiDAR 4.77 m |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | t3 f10–19, +25%; P1 f15 khung dài hơn xe, f9 khớp |
| size_drift (yaw_flip) | 03 | 1 | 1 | 1 | 0 | 1/1 | t2 f6–9, lật 180°; P3 f7 mũi box ngược, f5 bình thường |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | t4, t6 f11–12, 84 m/s; P3 f12: t4 và t6 đổi ID cho nhau |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | t90 f4–11, 0 điểm; P4 f4 cam01 và f8 cam05: box trên đường trống |
| point_drop (nhánh B) | 01–04 | 0 | — | — | — | 0 cờ | tỉ lệ điểm/trung vị track thấp nhất 0.663 > 0.5 |
| ground_gap (nhánh B) | 01–04 | 0 | — | — | — | 0 cờ | \|đáy − mặt đất\| max 0.107 m < 0.3 |

Tổng 8 cờ: seq01 2 · seq02 0 · seq03 4 · seq04 2. **Đã xem 8/8, đúng 8, sai 0 → precision 8/8 trên seq01–04** (đúng/đã xem, theo cờ).

Bỏ sót: luật `moving_only` chỉ báo cam05 seq03 f0–9, nhưng lỗi sync kéo dài f0–19, tức cờ phủ 10/20 frame của sự kiện này. Recall cho toàn bộ seq01–04 không có mẫu số, vì nhóm không kiểm kê độc lập mọi lỗi (chỉ mở ảnh nơi số đo gợi ý). Từ f10 các xe chạy t7, t9 đi xa nên độ lệch pixel nhỏ (4–7 px), trung vị xe chạy bị kéo xuống dưới ngưỡng dù t8 vẫn lệch 48–118 px (f10–15). Không chỉnh ngưỡng sau khi thấy điều này (ngưỡng đã khóa bằng tag `lock-d27`); ghi lại làm giới hạn của luật: lấy trung vị nên dễ bỏ sót khi chỉ một xe chạy ở gần.

Quỹ mở ảnh: seq01–04 dùng 22/30 (seq01 7 · seq02 3 · seq03 9 · seq04 3). Một lượt seq01 (f5 cam03 t4) được ghi "không hợp lệ" vì task CVAT 70 tạo trên bản 2.83 nên thiếu calibration; vẫn tính vào quỹ. Mỗi sequence ≤ 10, mỗi track ≤ 3. Còn 8 lượt cho sequence_05 (trần 10/sequence nhưng quỹ nhóm chỉ còn 8). Kế hoạch gốc (20 dòng, `ket-qua/mo_anh_de_xuat.csv`) đổi lượt 2–3 sang t2/t9 vì t4/t7 bị xe khác che ở cam03.

## Sequence sạch và ngưỡng

`sequence_02` không có cờ nào. Số đo cao nhất của nó: góc lệch theo frame 0.24° (cam05; ngưỡng 0.5°), chênh chạy−đỗ 4.5 px (cam03 f1; ngưỡng 5.5), residual trung vị track cao nhất 4.6 px (t8); riêng f1 cam03 xe chạy t7 lệch 8.1 px. Các số này nằm trong cụm nhiễu của 11 camera không có lỗi sync (12 camera seq01–04 trừ seq03 cam05; seq01 cam03 lỗi calib nhưng xe đỗ và xe chạy dời cùng nhau nên không làm lệch chênh chạy−đỗ), nên không thấy dấu hiệu ngưỡng quá lỏng. P2 mở 3 lượt đối chứng seq02 trên CVAT 2.85: f1 cam03 t7 (xe chạy lệch cao nhất, 8.1 px), f1 cam03 t2 (xe đỗ cùng ảnh), f1 cam05 t1; cả 3 khung khớp thân xe.

Điều chỉnh vì sequence sạch: cụm nhiễu (seq02 và các camera không lỗi) được dùng làm sàn cho `moving_px` — đặt 5.5 px, giữa 4.48 (nhiễu cao nhất) và 6.28 (đoạn lỗi thấp nhất), thay cho 6.0 vốn chỉ cách đoạn lỗi 0.28 px. Kết quả: seq02 không có cờ với ngưỡng này, và 3 lượt mở ảnh không thấy lỗi, kể cả ở chỗ số đo cao nhất (f1 cam03 t7) → không có cờ sai và không có dấu hiệu ngưỡng quá chặt hay quá lỏng trên sequence sạch. Giới hạn: 3 lượt chỉ là mẫu, không phủ hết 60 ảnh.

## Xe đỗ / xe chạy theo camera (nhánh B)

Nguồn: `python scripts/park_vs_move.py --thresholds ket-qua/thresholds.yaml --out ket-qua/xe_do_xe_chay.csv data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04`. Đỗ/chạy theo `moving_speed_ms` = 3.0 m/s. px = trung vị khoảng cách tâm cuboid chiếu ↔ detection 2D.

| Seq | Cam | Đỗ px | Chạy px | Chạy − đỗ | Chữ ký | Frame lệch | Đỗ trước → trong đoạn | Chạy trước → trong đoạn |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| 01 | cam01 | 2.4 | 2.0 | −0.4 | khong | — | | |
| 01 | **cam03** | 15.8 | 13.3 | −2.6 | **calib** | **8–19** | **1.4 → 18.7** | **2.9 → 20.5** |
| 01 | cam05 | 2.4 | 2.2 | −0.3 | khong | — | | |
| 02 | cam01 | 1.7 | 2.3 | 0.6 | khong | — | | |
| 02 | cam03 | 1.6 | 3.1 | 1.5 | khong | — | | |
| 02 | cam05 | 2.1 | 2.5 | 0.4 | khong | — | | |
| 03 | cam01 | 2.2 | 1.7 | −0.5 | khong | — | | |
| 03 | cam03 | 2.1 | 2.2 | 0.2 | khong | — | | |
| 03 | **cam05** | 2.1 | 9.6 | **7.5** | **sync** | **0–19 (cờ 0–9; mắt người xác nhận tới 19)** | 1.9 (f0–9) | 12.5 (f0–9) |
| 04 | cam01 | 2.6 | 2.1 | −0.5 | khong | — | | |
| 04 | cam03 | 1.8 | 2.9 | 1.1 | khong | — | | |
| 04 | cam05 | 3.1 | 2.3 | −0.8 | khong | — | | |

**Kết luận (số đo + mắt người, theo `audit_log.csv`):**

- **seq01 cam03 = calibration.** Từ frame 8 cả xe đỗ (1.4 → 18.7 px) lẫn xe chạy (2.9 → 20.5 px) cùng dời ~17–18 px, không phụ thuộc tốc độ; 18.7 px ≈ 1.07° (1000·tan), góc theo frame 1.03–1.16° > 0.5°. Bước nhảy từ frame 8 rồi giữ đến 19.
- **seq03 cam05 = đồng bộ thời gian.** Trong frame 0–9 xe đỗ 1.9 px (khớp) còn xe chạy 12.5 px. Cùng các xe chạy đó trên cam01/cam03 chỉ lệch 0–4 px, nên lỗi nằm ở cam05, không phải nhãn.
- **Khoảng frame của lỗi sync: f0–19 (đã xác nhận).** P3 ghi ở f12 "xe t8 tụt lại sau box", ở f18 "xe t7 tụt sau box" và kiểm lại thấy còn tới f19, nên lỗi không dừng ở f9 như cờ báo. Theo từng track trên cam05: t7 (11.5 m/s) lệch 18 → 9 px ở f0–9 và 4–7 px ở f10–19, trong khi cùng xe trên cam01/cam03 chỉ 0–4 px; t8 lệch tăng 10 → 74 px (f12) → 118 px (f15) rồi tâm box ra khỏi ảnh từ f16 (x ≈ −57 px) nên không còn đo được; t10 ra khỏi cam05 sau f4. Ở f18–19 xe chạy 3.3–5.9 px còn xe đỗ 0.8–6.4 px, số không tách được hai nhóm.

## Hold-out sequence_05 (chạy một lần sau tag `lock-d27`)

Lệnh (chạy đúng một lần, ngưỡng tại tag `lock-d27`, commit b521d93): `python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv` → 3 cờ.

| Luật | Cờ | Đã xem | Đúng | Sai | Bằng chứng mở ảnh (P1, CVAT 2.85, task 72) |
| --- | --- | ---: | ---: | ---: | --- |
| calib_step | cam01 f12–19, 0.75° | 1 | 1 | 0 | f11 xe đỗ t2 khớp; f15 xe đỗ t2 và xe chạy t7 cùng lệch trái (màu xe lộ mép phải) |
| implied_speed | t3 f14–15, 95 m/s | 1 | 1 | 0 | f14 cam05 t3 ôm xe đỗ; f14 cam03 không có khung t3 (xe đỗ nằm ngoài ảnh cam03); f15 cam03 t3 ôm đúng chiếc xe mà t8 ôm ở f14 cam03 → đổi ID |
| implied_speed | t8 f14–15, 91 m/s | 1 | 1 | 0 | f15 cam05 t8 nằm đúng chỗ xe đỗ t3 ôm ở f14 |

Precision hold-out **3/3** (đúng/đã xem): khớp 8 lượt seq05 trong `audit_log.csv` (P3, `ff5c42e`) và `checked/correct` = `yes`/`yes` cho cả 3 cờ trong `flags_holdout.csv` (P2, `f80bc1d`). Không gộp với 8/8 của seq01–04. Số đo xe đỗ / xe chạy cam01 (`park_vs_move.py`, chỉ đọc số, không chạy lại bộ kiểm cờ): trước f12 đỗ 2.3 px, chạy 2.1 px; trong f12–19 đỗ 13.4 px, chạy 12.4 px → cùng dời, là calibration, không phải sync. cam03 và cam05 không có dấu hiệu (chạy − đỗ 0.3 và −0.1 px). Vị trí trong nhãn: đến f14 t3 ở (18.9, −6.0) và t8 ở (14.3, 1.8); từ f15 hai ID đổi chỗ → đổi ID, lỗi nhãn.

Số đo calib/sync từng camera seq05 (cùng `park_vs_move.py`, ngưỡng tại tag; px là trung vị trên cả 20 frame; góc 0.83° là frame cao nhất, còn giá trị cờ 0.75° là của đoạn f12–19):

| Camera | Xe đỗ px | Xe chạy px | Chạy − đỗ px | Chạy − đỗ max theo frame px (ngưỡng 5.5) | Góc max theo frame ° (ngưỡng 0.5) | Dấu hiệu |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| cam01 | 5.4 | 3.2 | −2.2 | 0.5 | 0.83 | calib từ f12 (đỗ 2.3 → 13.4 px, chạy 2.1 → 12.4 px) |
| cam03 | 2.3 | 2.6 | 0.3 | 1.6 | 0.24 | không |
| cam05 | 2.2 | 2.1 | −0.1 | 1.9 | 0.24 | không |

t3 (xe đỗ, 0.66 m/s) thấy ở cam01, cam05 suốt sequence và ở cam03 từ f15; t8 (xe chạy, 6.18 m/s) thấy ở cam01, cam05 và ở cam03 đến f14. Vì vậy bước nhảy t3/t8 tại f15 hiện ở cả ba camera; ở cam03 nó là chỗ khung "chuyển" từ t8 sang t3.

Quỹ: seq05 dùng 8 lượt; tổng nhóm 30/30 (hết quỹ). Đối soát: `audit_log.csv` có đủ 30 dòng (seq01 7 · seq02 3 · seq03 9 · seq04 3 · seq05 8), mỗi sequence ≤ 10, mỗi track ≤ 3; 8 dòng seq05 khớp nguyên văn bàn giao của P1. Trong `qc6.csv`, hai cờ t3/t8 đếm một lần tại cam05, camera mở ảnh đầu tiên cho hai track này (f14 t3, f15 t8); cam05 vẫn Release phần calib/sync, còn nhãn t3/t8 Rework cấp track.
