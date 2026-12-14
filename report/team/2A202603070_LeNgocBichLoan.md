# Báo cáo cá nhân — LeNgocBichLoan-2A202603070

## 1. Thông tin thành viên

- Họ tên: Lê Ngọc Bích Loan
- MSSV: 2A202603070
- Email: lengocbichloan5@gmail.com
- Bí danh & vai trò trong nhóm: P4, Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số); phụ trách sequence_04.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Em không tự đặt ngưỡng mà tham gia kiểm chứng các ngưỡng do trưởng nhóm đề xuất và phê duyệt trên seq04. Ngưỡng chiều dài xe hợp lệ là 3–6 m, trong khi track 5 dài 9,50 m; ngưỡng no_support là dưới 10 điểm LiDAR trong ít nhất 3 frame, trong khi track 90 có 0 điểm trong 8 frame liên tiếp. Cả hai trường hợp đều vượt ngưỡng bất thường rõ ràng, không chỉ nằm sát biên.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): sequence_04 / f4 / track 90 / cam01, đúng (no_support). Cuboid nằm trên mặt đường trống, không có xe; 0 điểm LiDAR ở cả 8 frame f4–11.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu em chỉ xem ảnh camera của track 5 nên nghi ngờ cuboid có vấn đề nhưng chưa chắc chắn. Sau khi kiểm tra LiDAR, em thấy cuboid dài 9,50 m, trong khi cụm điểm thực tế của xe chỉ dài khoảng 4,77 m, giúp em có bằng chứng mạnh hơn để kết luận lỗi kích thước cuboid. Qua đó, em nhận thấy cần đối chiếu nhiều nguồn dữ liệu trước khi đưa ra quyết định.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Dấu hiệu em tin tưởng nhất là so sánh độ lệch giữa vật đứng yên và vật đang chuyển động: nếu cả hai đều lệch thì nghiêng về lỗi calibration, còn nếu xe đỗ khớp nhưng xe chạy lệch thì nghiêng về lỗi đồng bộ. Tại seq01 cam03, xe đỗ lệch 18,7 px và xe chạy lệch 20,5 px, cho thấy khả năng lỗi calibration. Tại seq03 cam05, xe đỗ lệch 1,9 px nhưng xe chạy lệch 12,5 px, cho thấy khả năng lỗi đồng bộ.

### Công việc đã làm

| Việc | Kết quả |
| --- | --- |
| Môi trường | CVAT 2.83.0 → 2.85.0 để cuboid hiện trên ảnh; task và annotation các lab trước giữ nguyên |
| Task CVAT seq04 | 20 frame, 3 camera, 11 track |
| Kiểm LiDAR | 20/20 frame cho track 5 và track 90 |
| Kiểm camera | 3/3 lượt: f0 cam01 t5, f4 cam01 t90, f8 cam05 t90 |
| QC | `qc6.csv` 15 dòng, `decision.md` |

### Phương pháp

1. Chạy lại bộ luật trên seq04 để tái lập `flags_04.csv`.
2. Đo trên point cloud: số điểm trong cuboid, chiều dài cụm điểm, khoảng trống hai đầu.
3. Xem camera đúng 3 lượt được phân bổ, ghi quan sát trước khi kết luận.
4. Đếm cờ theo quy tắc nhóm: mỗi cờ một lần; t5 và t90 tính tại cam01.

### Hai cờ đã xác minh

| Cờ | Số đo LiDAR | Quan sát camera | Đề xuất |
| --- | --- | --- | --- |
| track 5, size_plausible, f0–19 | cuboid dài 9.50 m, cụm điểm 4.77 m; trống đầu 2.32–2.42 m, đuôi 2.31–2.41 m (đầu = phía yaw); 209–316 điểm/frame cao hơn đáy 0.15 m | f0 cam01: xe con thật, bị che một phần, nhìn dọc thân xe nên ảnh không đo được chiều dài | cờ đúng; chắc chắn cao khi gộp LiDAR, riêng ảnh là vừa |
| track 90, no_support, f4–11 | 0 điểm trong cuboid ở 8/8 frame; không có điểm cao hơn mặt đất nằm ngoài các cuboid đã gán | f4 cam01 và f8 cam05: mặt đường trống | cờ đúng; chắc chắn cao |

Cả hai cờ đã được P2 ghi `checked=yes`, `correct=yes` trong `flags_04.csv`.

### Quyết định QC cho seq04

- cam01, cam05: Rework (LBL): sửa t5 còn khoảng 4.8 m, xóa t90 f4–11. Calibration và đồng bộ không lỗi (chạy−đỗ max 4.0 và 2.9 px, ngưỡng 5.5).
- cam03: Release theo số đo (đỗ 1.8 px, chạy 2.9 px), không mở ảnh.

### Hạn chế

- Ảnh không đo được chiều dài track 5; kết luận dựa vào LiDAR.
- Track 90 chỉ được xem ảnh ở 2 trong 8 frame.
- Bằng chứng cho biết cuboid sai, không cho biết vì sao lỗi phát sinh.
- Số đo hold-out seq05 lấy từ `check_report.md`; tôi không có dữ liệu seq05 để tái lập.
- Số liệu seq01–03 trong `qc6.csv` lấy từ CSV nhóm; máy tôi chỉ có dữ liệu seq04 để tái lập.

### Sử dụng AI

Trợ lý AI (Claude Code) đã: nâng cấp CVAT, chạy script trên số liệu LiDAR/CSV, soạn `qc6.csv`, `decision.md`, phần này của báo cáo và cập nhật Sheet nhóm. Theo cho phép của trưởng nhóm, AI đã commit và push các tệp QC; báo cáo cá nhân này AI commit và push khi tôi đồng ý. Sáu mục phản tư và Exit ticket do tôi tự soạn; AI chèn vào báo cáo, chỉ chỉnh định dạng và đối chiếu số liệu. Tôi xác nhận Coach đã cho phép sử dụng AI. AI không nhận ảnh hay ảnh chụp CVAT; kết luận trên ảnh do tôi tự quan sát. Cách kiểm lại: chạy lại `flags_04.csv` và `track_health_04.csv` khớp bản đã push; số điểm trong checklist của tôi khớp 20/20 frame với phép tính lại từ file PCD.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `qc6.csv` (15 dòng), `decision.md`; 3 lượt quan sát seq04 đã có trong `audit_log.csv`.
- Kết quả chung đã push (14/12, commit `281b0f0`): `qc6.csv` 8 Release, 7 Rework, 0 Hold và `decision.md`. Precision seq01–04 8/8; hold-out seq05 3/3. Nhật ký 30/30 lượt.
- Nguồn số liệu: `ket-qua/flags_04.csv`, `ket-qua/track_health_04.csv`, `ket-qua/xe_do_xe_chay.csv`, `ket-qua/mo_anh_de_xuat.csv` (dòng 17–19).
- Kiểm tra ngày 14/12: `test_labkit` OK, `test_rules_b` OK; script kiểm QC riêng 28/28; checkpoint `team`, `thresholds`, `flags`, `holdout` đạt; `submit` còn chờ báo cáo cá nhân của P2. Tag `lock-d27` giữ tại `b521d93`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Em nhận định đây nhiều khả năng là lỗi đồng bộ thời gian (synchronization), mã nguyên nhân SNS. Vật đứng yên ít chịu ảnh hưởng của sự lệch thời gian giữa camera và LiDAR, trong khi xe đang chạy đã thay đổi vị trí giữa hai thời điểm ghi nhận. Tuy nhiên, đây là nhận định có khả năng cao, chưa loại trừ hoàn toàn các nguyên nhân khác.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Cần khóa ngưỡng trước khi chạy seq05 để đảm bảo tính độc lập của tập hold-out và đánh giá khả năng áp dụng ngưỡng trên dữ liệu mới. Nếu xem kết quả seq05 rồi mới điều chỉnh ngưỡng thì phép đánh giá không còn độc lập. Tag `lock-d27` là mốc ghi nhận phiên bản ngưỡng đã được nhóm khóa.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là lỗi đổi Track ID hoặc lỗi vị trí cuboid, vì vận tốc 80 m/s tương ứng với tâm cuboid dịch chuyển 8 m trong 0,1 giây, một mức bất thường đối với xe con trong bối cảnh dữ liệu đang kiểm tra. Em sẽ chọn mở ảnh tại frame ngay sau thời điểm vận tốc tăng đột biến, ở camera nhìn rõ phương tiện, chẳng hạn seq03 cam01 tại f12 đối với trường hợp track 4 và 6 có vận tốc suy ra 84 m/s, rồi đối chiếu với thông tin track ở frame trước. Nếu ID chuyển sang xe khác thì nghiêng về lỗi đổi Track ID; nếu ID vẫn thuộc cùng chiếc xe nhưng cuboid lệch khỏi vị trí xe thì nghiêng về lỗi vị trí cuboid.
