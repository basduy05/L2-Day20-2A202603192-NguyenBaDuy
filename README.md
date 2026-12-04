# Lab Ngày 20 · Xưởng nhãn video Road/SVM

Bài thực hành AI20K K5 về gán nhãn video giao thông bằng CVAT, kiểm tra chất lượng nhãn và đo mức đồng thuận giữa người gán nhãn (IAA). Dữ liệu gồm 10 clip (`c01`–`c10`), mỗi clip có 20 ảnh (tổng 200 frame). Chia đều 4 thành viên, **mỗi người đúng 3 clip = 60 frame**: cặp **Duy + Nhật Anh** cùng gán độc lập overlap `c01` (+ 2 clip riêng/người), cặp **Cường + Hùng** cùng gán độc lập overlap `c02` (+ 2 clip riêng/người).

## Chạy trên máy

Từ thư mục gốc của repo, cài các thư viện Python và mở menu của bài lab.

```powershell
python -m pip install requests numpy opencv-python
python scripts/run_lab20.py
```

| Chọn | Thao tác |
| --- | --- |
| `1` | Kết nối CVAT và tạo 12 job cho vòng 1 (chia đều 3 clip = 60 frame/người). |
| `2` | Tạo 4 job cho vòng 2 (đổi chéo overlap: Duy + Nhật Anh sửa `c02`, Cường + Hùng sửa `c01`). |
| `3` | Đóng gói 12 file ảnh `.zip` để nhập vào CVAT thủ công. |
| `4` | Tải nhãn theo `cvat_manifest.json`, chạy QC 2, tính IAA và gộp nhãn. |
| `5` | Chạy QC 2, tính IAA và gộp nhãn từ các tệp XML có sẵn. |

Để chạy bước 5, xuất nhãn từ CVAT theo định dạng **CVAT for video 1.1**, bỏ chọn **Save images**, rồi đặt các tệp XML vào `cvat_export/`. Giữ mã clip trong tên tệp, ví dụ `team_c01_duy.xml`, để script ghép đúng clip.

## Dữ liệu và tài liệu

- [Ảnh theo clip](frames/) và [bảng tổng hợp ảnh](contact_sheet.jpg)
- [Hướng dẫn nhập CVAT và phân công job](cvat_jobs/README_CVAT_IMPORT.md), [gói ZIP](cvat_jobs/) và [cấu hình nhãn CVAT](cvat_labels_road_v0.json)
- [Kế hoạch bài Lab Ngày 20](Ke_Hoach_Lab_Day20_Road_SVM.md) và [bảng nguồn dữ liệu](sources.csv)
- [Báo cáo QC 2 và gộp dữ liệu](merged_dataset/summary_report.md) và [báo cáo IAA](iaa_report.md)

Theo báo cáo hiện có, giấy phép nguồn của 10 clip đang chờ xác nhận. Báo cáo IAA đang chờ các bản xuất XML từ ít nhất hai người cho cùng một clip.
