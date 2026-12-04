# Lab Ngày 20 · Xưởng nhãn video Road/SVM (`team01`)

Bài thực hành AI20K K5 về gán nhãn video giao thông bằng CVAT, kiểm tra chất lượng nhãn (Phiếu QC 2 mở rộng) và đo mức đồng thuận giữa người gán nhãn (IAA).

- **Dữ liệu:** 10 clip (`c01`–`c10`), mỗi clip đúng 20 frame (`1280×720`, `5 fps`, đặt tên chuẩn `team01_cXX_%03d.jpg`, tổng **200 frame**, 0 frame trùng lặp), gồm **9 clip ban ngày + 1 clip ban đêm (`c09`)**, đủ 4 loại cảnh bắt buộc (`3 giao_lo_co_den`, `2 vach_ro`, `2 hem_vach_mo`, `3 nhieu_bien`).
- **Phân công chia đều 60 frame/người (12 Job Round 1 / 4 Job Round 2 đổi chéo):**
  - **Nguyễn Bá Duy (`HV01`):** `c01` *(OV1)*, **`c09` *(ban đêm)***, `c03` *(60f)* — R2 sửa `c02` + Reviewer R2 (`c01_gold`, QC 2, `decision.md`).
  - **Hoàng Nhật Anh (`HV02`):** `c01` *(OV1)*, `c04`, `c06` *(60f)* — R2 sửa `c02` + Guideline Owner R2 (`v1`, `changelog.md`, IAA `v0 → v1`).
  - **Nguyễn Đức Cường (`HV03`):** `c02` *(OV2)*, `c05`, `c07` *(60f)* — R2 sửa `c01` + Gold Lead `c02`.
  - **Phạm Mạnh Hùng (`HV04`):** `c02` *(OV2)*, `c08`, `c10` *(60f)* — R2 sửa `c01` + biên tập 5 Slide Present.
- **Hệ nhãn (`cvat_labels_road_v0.json`):** 5 lớp chính gọn nhẹ (`lane`, `drivable`, `traffic_light` với `color` `mutable=true`, `traffic_sign`, `crosswalk`).

## Chạy trên máy

Từ thư mục gốc của repo, cài thư viện Python và mở menu bài lab:

```powershell
python -m pip install requests numpy opencv-python pillow
python scripts/run_lab20.py
```

| Chọn | Thao tác |
| :---: | :--- |
| `1` | Kết nối CVAT và tạo Project + 12 Job Round 1 (chia đều 3 clip = 60f/người). |
| `2` | Tạo thêm 4 Job Round 2 (đổi vai & đổi chéo overlap: Duy+Nhật Anh sửa `c02`, Cường+Hùng sửa `c01`). |
| `3` | Chế độ Offline: đóng gói 12 file `.zip` (3 file/người) để nhập vào CVAT thủ công. |
| `4` | Tải nhãn XML 1.1 theo `cvat_manifest.json`, chạy QC 2, tính IAA và gộp 200 frame. |
| `5` | Chạy QC 2, tính IAA và gộp 200 frame từ các tệp XML có sẵn trong `cvat_export/`. |

Để đồng bộ trực tiếp 5 nhãn lên Project CVAT hiện có mà không tạo Project mới:
```powershell
python scripts/cvat_auto_assign.py --round 1 --sync-labels
```

## Dữ liệu và tài liệu

- [Ảnh theo clip](frames/) và [bảng tổng hợp ảnh](contact_sheet.jpg)
- [Kế hoạch thực chiến Lab Ngày 20](Ke_Hoach_Lab_Day20_Road_SVM.md) và [bảng nguồn dữ liệu](sources.csv)
- [Guideline chi tiết v0](GUIDELINE.md) và [Guideline tóm tắt 1 trang](guideline_v0.md)
- [Hướng dẫn nhập CVAT và phân công job](cvat_jobs/README_CVAT_IMPORT.md), [12 gói ZIP Round 1](cvat_jobs/) và [cấu hình 5 nhãn CVAT](cvat_labels_road_v0.json)
- [Báo cáo QC 2 và gộp dữ liệu](merged_dataset/summary_report.md) và [báo cáo IAA](iaa_report.md)

> **Lưu ý `QCD-25`:** URL video ban đêm (`c09`) và giấy phép Creative Commons (`CC BY`) trong `sources.csv` đang ở trạng thái chờ xác minh trước mốc 10:05. Báo cáo IAA và XML gộp sẽ được tạo khi có file export XML 1.1 thật trong `cvat_export/`.
