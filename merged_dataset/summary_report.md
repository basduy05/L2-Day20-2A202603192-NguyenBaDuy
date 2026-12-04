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
| *(Chưa có file XML nào trong `cvat_export/`)* | 0 | 0 | 0 | 0 | 0 | 0 |

## 3. Đo Đồng thuận (IAA) trên các Overlap Clip
*Chưa có cặp file cùng `clip_id` (ví dụ `c01` của 2 người) trong `cvat_export/` để tính IAA.*

## 4. Kết quả Gộp Dataset & Gợi ý Quyết định (Luật 5 bước)
- **File XML gộp 200 frame:** `Chưa tạo`
- **Tổng số hình đã kiểm tự động:** `0` · **Lỗi chính (QCV-21+22):** `0` (0.00%) · **Lỗi nhẹ (QCV-23):** `0`
- **Gợi ý quyết định:** **CHƯA ĐỦ MẪU KIỂM (< 60 nhãn) — Cần gán & kiểm thêm**
