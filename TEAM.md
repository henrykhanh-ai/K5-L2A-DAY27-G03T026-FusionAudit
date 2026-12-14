# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): G03T026
- Lớp / Level: K5-L2A
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2A-DAY27-G03T026-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Duy Khánh | 2A202603055 | 26ai.khanhnd5@vinuni.edu.vn | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố), chủ repo |
|   2 | Nguyễn Việt Quân | 2A202603035 | quannguyenviet99@gmail.com | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Thị Thúy An | 2A202603094 | nguyenthithuyan091005@gmail.com | P3 | Trưởng nhật ký (kiêm Điều phối): ghi `audit_log.csv`, giữ quỹ 30 lượt, giữ giờ, làm 5 slide |
|   4 | Lê Ngọc Bích Loan | 2A202603070 | lengocbichloan5@gmail.com | P4 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |

Nhóm 4 người, không có P5; P3 kiêm Điều phối.

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

Phân máy CVAT: P1 `sequence_01` + `sequence_05` (hold-out) · P2 `sequence_02` · P3 `sequence_03` · P4 `sequence_04`.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 2 (cam03) — điểm LiDAR, cuboid và khối xe trên ảnh trùng khớp (P1 xem trên CVAT, task 71).
- Xe chạy track: 9 (cam03) — ba nhân chứng cũng khớp.
- Nhân chứng đang bất đồng (nếu có): không có ở frame 0.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
