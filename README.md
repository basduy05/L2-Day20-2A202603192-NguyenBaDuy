# Lab Ngày 20 · Xưởng nhãn video Road/SVM (`team01`)

Gói sản phẩm hoàn chỉnh bài thực hành **AI20K K5 — Lab Ngày 20** của nhóm 4 thành viên: **Nguyễn Bá Duy (`HV01`)**, **Hoàng Nhật Anh (`HV02`)**, **Nguyễn Đức Cường (`HV03`)**, **Phạm Mạnh Hùng (`HV04`)**.

- **Dữ liệu:** 10 clip (`c01`–`c10`), mỗi clip 20 frame (`1280×720`, `5 fps`, `team01_cXX_%03d.jpg`, tổng **200 frame**, `QCD-27 = 0` lỗi), gồm **9 clip ban ngày + 1 clip ban đêm (`c09`)**, đủ 4 loại cảnh (`3 giao_lo_co_den`, `2 vach_ro`, `2 hem_vach_mo`, `3 nhieu_bien`).
- **Nhãn thực tế của cả 4 thành viên (`cvat_export/`):** Đủ **12 file XML 1.1** (`108` track, `1.736` hình hiển thị — chia đều **3 clip = 60 frame/người**):
  - **Nguyễn Bá Duy (`HV01`):** `c01` *(OV1)*, `c03`, `c09` *(ban đêm)* — 21 track / 344 hình
  - **Hoàng Nhật Anh (`HV02`):** `c01` *(OV1)*, `c05`, `c06` — 24 track / 310 hình
  - **Nguyễn Đức Cường (`HV03`):** `c02` *(OV2)*, `c07`, `c08` — 32 track / 520 hình
  - **Phạm Mạnh Hùng (`HV04`):** `c02` *(OV2)*, `c04`, `c10` — 31 track / 562 hình
  - Kèm 2 bản chuẩn thống nhất: **`team01_c01_gold.xml`** (13 track, 0 flicker) và **`team01_c02_gold.xml`** (14 track, 0 flicker), cùng file gộp 200 frame `merged_dataset/merged_annotations.xml` (93 track).

## Đủ 8 hạng mục nộp (Theo Mục 7 `Lab_Day_20.html`)

| # | Hạng mục yêu cầu | File trong repo |
| :-: | :--- | :--- |
| **1** | Dữ liệu & nguồn | [sources.csv](sources.csv) · [contact_sheet.jpg](contact_sheet.jpg) · `frames/` (`c01`–`c10`, 200 ảnh) |
| **2** | Guideline & Changelog | [guideline_v0.pdf](guideline_v0.pdf) *(1 trang)* · [guideline_v1.pdf](guideline_v1.pdf) *(1 trang)* · [changelog.md](changelog.md) · [GUIDELINE.md](GUIDELINE.md) |
| **3** | Nhãn CVAT 1.1 & Team-Gold | `cvat_export/` (12 XML của 4 thành viên + `team01_c01_gold.xml` + `team01_c02_gold.xml`) · [merged_annotations.xml](merged_dataset/merged_annotations.xml) |
| **4** | Đo đồng thuận (IAA) | [iaa_report.md](iaa_report.md) *(F1 `c01=0.414`, `c02=0.717`, `lane=5.08 px`, `kappa=0.752`, đối chiếu `team-gold` F1 TB `0.799`, $\kappa$ `0.870`)* |
| **5** | Đánh giá Pre-label | [prelabel_report.md](prelabel_report.md) *(thực nghiệm thật `YOLOv8n` COCO trên `c03`: 0% giữ, 100% sửa, 60% bỏ sót, 1 ID switch)* |
| **6** | Edge cases & 3 Form CR | [edge_cases.csv](edge_cases.csv) *(7 ca thật)* · [cr_forms.md](cr_forms.md) *(3 Form CR đủ 10 cột)* · `evidence_blurred/` *(100% ảnh mờ biển số/mặt/logo `QCD-26`)* |
| **7** | Phiếu QC 2 & Memo 5 dòng | [qc2_sheet.csv](qc2_sheet.csv) *(80 nhãn mẫu ≥ 60 trên `c03`–`c10`, 4 lỗi chính = `5.0%`)* · [decision.md](decision.md) *(Quyết định: **Hold**)* · [summary_report.md](merged_dataset/summary_report.md) |
| **8** | Slide Present (5 slide) | [present.pdf](present.pdf) *(đúng khuôn 5 slide Task 7, số liệu thật, ảnh làm mờ `QCD-26`)* |

## Chạy lại bộ công cụ tự động hóa

```powershell
python -m pip install requests numpy opencv-python pillow matplotlib
python scripts/run_lab20.py
```

- Tài liệu vận hành nhóm: [Ke_Hoach_Lab_Day20_Road_SVM.md](Ke_Hoach_Lab_Day20_Road_SVM.md) · [cvat_labels_road_v0.json](cvat_labels_road_v0.json) · [phan_cong_cvat.md](phan_cong_cvat.md)
