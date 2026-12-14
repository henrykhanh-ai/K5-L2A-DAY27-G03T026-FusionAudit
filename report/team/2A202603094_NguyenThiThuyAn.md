# Báo cáo cá nhân — NguyenThiThuyAn-2A202603094

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thị Thúy An
- MSSV: 2A202603094
- Email: nguyenthithuyan091005@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký kiêm Điều phối (ghi `audit_log.csv`, giữ quỹ 30 lượt, làm 5 slide); máy CVAT `sequence_03`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: không đề xuất ngưỡng (P1 chốt). Số em dựa vào khi xem seq03 là `moving_px` 5.5 px (chạy−đỗ seq03 cam05 là 9.7 px, xe đỗ 1.9 px, xe chạy 12.5 px) và `yaw_jump_deg` 90° (t2 nhảy 180°).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `implied_speed` seq03 f12 cam01 t4/t6, báo 84 m/s, **đúng**: t4 nhảy từ xe A sang xe B, t6 nhảy sang xe A, hai ID đổi chỗ nhau.
- Một lần đổi ý khi thấy số liệu mới: em tưởng cờ `moving_only` seq03 cam05 chỉ đúng ở f0–9. Sau khi xem lại t8 f12 (box lệch lên, xe tụt sau box) và t7 f18 (vẫn tụt tới f19), em kết luận lỗi sync kéo dài f0–19. Ở `yaw_flip` t2 em đổi cách lập luận: ban đầu so hướng với t4, t6, nhưng xe đỗ cùng dãy vốn không cùng hướng (t1, t3 vs t5), nên căn cứ đúng là yaw t2 tự đổi 180° ở f6–9 rồi về lại ở f10.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: xe đỗ có lệch không. Xe đỗ khớp (1.9 px) mà xe chạy lệch (12.5 px) là đồng bộ (seq03 cam05); xe đỗ lệch (18.7 px) và xe chạy lệch như nhau (20.5 px) là calibration (seq01 cam03).

## 3. Bằng chứng

- `ket-qua/audit_log.csv`: em ghi toàn bộ 30 dòng (chỉ mình em ghi); 9 dòng seq03 là lượt em tự xem (`reviewer` P3); các dòng seq01, seq05 (P1), seq02 (P2), seq04 (P4) ghi theo báo cáo của từng bạn.
- `ket-qua/present.pdf`: 5 slide (ngưỡng, cờ đúng và giới hạn của cờ, calib vs sync, hold-out, quyết định).
- `report/team/group_report.md`: báo cáo nhóm.
- Nhận xét gửi P1: khoảng frame lỗi sync seq03 cam05 là f0–19, được ghi trong `ket-qua/check_report.md` và `qc6.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa ảnh và nhãn của camera đó, không phải calibration, vì calibration sẽ làm xe đỗ lệch giống xe chạy. Mã nguyên nhân gốc là `SNS` (chấp nhận cả `PRC`). Ví dụ seq03 cam05: xe đỗ 1.9 px, xe chạy 12.5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 dùng để kiểm tra ngưỡng trên dữ liệu chưa thấy. Nếu chỉnh ngưỡng sau khi thấy kết quả seq05 thì precision đo ra chỉ phản ánh ngưỡng đã vừa với seq05, không còn là bằng chứng ngưỡng dùng được ở lô mới. Nhóm khóa bằng tag `lock-d27` và chạy hold-out một lần.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) Hai ID đổi chỗ nhau (ID nhảy sang xe khác), (b) cuboid sai vị trí ở frame đó (nhãn lệch hoặc box ma). Mở ảnh ở frame ngay sau bước nhảy và xem box của ID đó nằm trên xe nào: nếu nằm trên xe khác mà ID kia chiếm chỗ xe cũ thì là đổi ID (seq03 f12: t4 và t6), nếu nằm trên chỗ trống thì là nhãn sai.
