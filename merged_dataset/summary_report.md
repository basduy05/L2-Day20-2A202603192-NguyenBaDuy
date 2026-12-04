# Báo Cáo Kiểm Tra QC 2, Đồng Thuận IAA & Gộp Dataset — Lab Ngày 20

## 1. Kiểm tra Dữ liệu (`QCD-25`, `QCD-27`)
- **Số clip / frame đã kiểm:** `10` clip / `200` frame
- **Lỗi nặng (`QCD-25`):** `11`
- **Lỗi nhẹ (`QCD-27`):** `0`
  - ⚠️ QCD-25 (c01): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c02): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c03): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c04): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c05): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c06): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c07): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c08): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c09): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold
  - ⚠️ QCD-25 (c09): Thieu/chua dien url_or_owner ('CAN_DIEN_URL_YOUTUBE_VIDEO_DEM (Driving Hanoi 4K - Night Drive - Vietnam)') -> Hold
  - ⚠️ QCD-25 (c10): Chua dien/xac nhan giay phep hop le ('CAN_XAC_MINH_CC_BY_TREN_YOUTUBE') -> Hold

## 2. Kiểm tra Chất lượng Video Track (`QCV-21..24`) từng File / Thành viên
| File XML | Số Track | Số Hình | QCV-21 (ID) | QCV-22 (Flicker) | QCV-23 (Giật) | QCV-24 (Occluded) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `team01_c01_gold.xml` | 13 | 179 | 0 | 0 | 11 | 11 |
| `team01_c01_HV01_duy.xml` | 9 | 141 | 0 | 1 | 7 | 0 |
| `team01_c01_HV02_anh.xml` | 10 | 149 | 0 | 0 | 20 | 7 |
| `team01_c02_gold.xml` | 14 | 280 | 0 | 0 | 5 | 0 |
| `team01_c02_HV03_cuong.xml` | 14 | 280 | 0 | 0 | 5 | 0 |
| `team01_c02_HV04_hung.xml` | 9 | 180 | 0 | 0 | 11 | 0 |
| `team01_c03_HV01_duy.xml` | 5 | 91 | 0 | 0 | 1 | 0 |
| `team01_c04_HV04_hung.xml` | 9 | 180 | 0 | 0 | 2 | 0 |
| `team01_c05_HV02_anh.xml` | 13 | 141 | 0 | 0 | 12 | 0 |
| `team01_c06_HV02_anh.xml` | 1 | 20 | 0 | 0 | 7 | 0 |
| `team01_c07_HV03_cuong.xml` | 8 | 98 | 0 | 0 | 18 | 0 |
| `team01_c08_HV03_cuong.xml` | 10 | 142 | 0 | 0 | 15 | 0 |
| `team01_c09_HV01_duy.xml` | 7 | 112 | 0 | 0 | 4 | 0 |
| `team01_c10_HV04_hung.xml` | 13 | 202 | 0 | 4 | 11 | 0 |

## 3. Đo Đồng thuận (IAA) trên các Overlap Clip
| Cặp file so sánh | F1 tổng | Độ lệch vạch (px) | Cohen's kappa | ID switch | Flicker |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `team01_c01_HV01_duy.xml` vs `team01_c01_HV02_anh.xml` | **0.414** | N/A | 0.789 | 0 | 1 |
| `team01_c02_HV03_cuong.xml` vs `team01_c02_HV04_hung.xml` | **0.717** | 5.08 px | 0.715 | 0 | 0 |

## 4. Kết quả Gộp Dataset & Gợi ý Quyết định (Luật 5 bước)
- **File XML gộp 200 frame:** `merged_dataset\merged_annotations.xml`
- **Tổng số hình đã kiểm tự động:** `2195` · **Lỗi chính (QCV-21+22):** `5` (0.23%) · **Lỗi nhẹ (QCV-23):** `129`
- **Gợi ý quyết định:** **Hold (cần bổ sung/xác nhận thông tin giấy phép QCD-25 trong sources.csv)**
