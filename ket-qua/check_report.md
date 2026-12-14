# Bảng đúng/sai của bộ kiểm tra · Day 27 · G03T026 (nhánh B)

> Trạng thái: NHÁP. Cột "Đã xem / Đúng / Sai / Precision" chờ T08: P3 ghi `audit_log.csv`, P2 điền `checked/correct` trong `flags_0N.csv`. Agent không điền kết luận nhìn ảnh.

Ngưỡng: `ket-qua/thresholds.yaml` (P1 duyệt 2026-12-14). Lệnh:
`python scripts/fusion_checks_l2.py --seq data/sequence_0N --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_0N.csv`

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | | | | | cam03 f8–19, 1.10° |
| moving_only | 03 | 1 | | | | | cam05 f0–9, chạy−đỗ 9.7 px |
| size_plausible | 04 | 1 | | | | | t5 l=9.50 m |
| size_drift | 01 | 1 | | | | | t3 f10–19, +25% |
| size_drift (yaw_flip) | 03 | 1 | | | | | t2 f6–9, lật 180° |
| implied_speed | 03 | 2 | | | | | t4, t6 f11–12, 84 m/s |
| no_support | 04 | 1 | | | | | t90 f4–11, 0 điểm |
| point_drop (nhánh B) | 01–04 | 0 | — | — | — | 0 cờ | tỉ lệ điểm/trung vị track thấp nhất 0.663 > 0.5 |
| ground_gap (nhánh B) | 01–04 | 0 | — | — | — | 0 cờ | \|đáy − mặt đất\| max 0.107 m < 0.3 |

Tổng 8 cờ: seq01 2 · seq02 0 · seq03 4 · seq04 2. Mỗi luật có ≤ 3 cờ nên kế hoạch xem **tất cả** cờ; danh sách 20 lượt (kèm đối chứng) ở `ket-qua/mo_anh_de_xuat.csv`; quỹ nhóm còn 10 lượt, đúng bằng trần 10 lượt/sequence cho sequence_05.

## Sequence sạch và ngưỡng

`sequence_02` không có cờ nào. Số đo cao nhất của nó: góc lệch theo frame 0.24° (cam05; ngưỡng 0.5°), chênh chạy−đỗ 4.5 px (cam03 f1; ngưỡng 5.5), residual trung vị track cao nhất 4.6 px (t8); riêng f1 cam03 xe chạy t7 lệch 8.1 px. Các số này nằm trong cụm nhiễu của 11 camera không lỗi, nên không thấy dấu hiệu ngưỡng quá lỏng; 3 lượt mở ảnh đối chứng seq02 (dòng 6–8 trong `mo_anh_de_xuat.csv`) để xác nhận.

Điều chỉnh vì sequence sạch: cụm nhiễu (seq02 và các camera không lỗi) được dùng làm sàn cho `moving_px` — đặt 5.5 px, giữa 4.48 (nhiễu cao nhất) và 6.28 (đoạn lỗi thấp nhất), thay cho 6.0 vốn chỉ cách đoạn lỗi 0.28 px. Kết quả: …(chờ T08: nếu seq02 mở ảnh thấy lệch thì ghi lại và nêu ngưỡng cần siết).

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
| 03 | **cam05** | 2.1 | 9.6 | **7.5** | **sync** | **0–9 (cờ); 10–19 chưa xác nhận** | 1.9 (trong đoạn) | 12.5 (trong đoạn) |
| 04 | cam01 | 2.6 | 2.1 | −0.5 | khong | — | | |
| 04 | cam03 | 1.8 | 2.9 | 1.1 | khong | — | | |
| 04 | cam05 | 3.1 | 2.3 | −0.8 | khong | — | | |

**Kết luận (từ số, chờ mắt người xác nhận):**

- **seq01 cam03 = calibration.** Từ frame 8 cả xe đỗ (1.4 → 18.7 px) lẫn xe chạy (2.9 → 20.5 px) cùng dời ~17–18 px, không phụ thuộc tốc độ; 18.7 px ≈ 1.07° (1000·tan), góc theo frame 1.03–1.16° > 0.5°. Bước nhảy từ frame 8 rồi giữ đến 19.
- **seq03 cam05 = đồng bộ thời gian.** Trong frame 0–9 xe đỗ 1.9 px (khớp) còn xe chạy 12.5 px. Cùng các xe chạy đó trên cam01/cam03 chỉ lệch 0–4 px, nên lỗi nằm ở cam05, không phải nhãn.
- **Khoảng frame của lỗi sync: cờ f0–9, f10–19 chưa xác nhận.** Theo từng track trên cam05: t7 (11.5 m/s) lệch 18 → 9 px ở f0–9 và 4–7 px ở f10–19, trong khi cùng xe trên cam01/cam03 chỉ 0–4 px; t8 lệch tăng 10 → 74 px (f12) → 118 px (f15) rồi tâm box ra khỏi ảnh từ f16 (x ≈ −57 px) nên không còn đo được; t10 ra khỏi cam05 sau f4. Ở f18–19 xe chạy 3.3–5.9 px còn xe đỗ 0.8–6.4 px, số không tách được hai nhóm. Lượt mở ảnh dòng 11 (seq03 f12 cam05 t8) và dòng 20 (seq03 f18 cam05 t7) dùng để chốt mốc cuối; quyết định chỉ mở rộng quá f9 nếu người xem thấy box tụt sau xe.
