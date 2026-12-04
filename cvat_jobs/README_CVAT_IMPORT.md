# Hướng dẫn nhập 12 Job Round 1 lên CVAT (`team01` — Chia đều 60 frame/người)

Toàn bộ 10 clip (`c01`–`c10`, mỗi clip 20 ảnh `1280×720`, đặt tên chuẩn `team01_cXX_%03d.jpg`) đã được đóng gói sẵn thành **12 file `.zip` Round 1** (chia đều **3 clip = 60 frame/người**, mỗi overlap clip 2 người check chéo độc lập).

## Cách 1: Tự động qua CVAT API (Khuyến nghị)
```powershell
python scripts/cvat_auto_assign.py --round 1 --sync-labels
```
*(Muốn tạo riêng cho 1 thành viên, thêm `--only-member duy`.)*

## Cách 2: Kéo thả thủ công bằng `.zip`
1. Tạo Project trên CVAT và dán toàn bộ nội dung [cvat_labels_road_v0.json](../cvat_labels_road_v0.json) vào tab **Raw** (5 lớp chính gọn nhẹ, `traffic_light.color` bật `mutable=true`).
2. Tạo 12 Task theo bảng dưới đây (chọn **Sorting method = Lexicographical**):

| STT | File `.zip` trong `cvat_jobs/` | Clip | Loại | Cảnh & Điều kiện | Người gán Round 1 *(60f/người)* |
| :-: | :--- | :---: | :---: | :--- | :--- |
| 1 | `team01_c01_HV01_duy.zip` | `c01` | **Overlap 1** | `giao_lo_co_den` (`ngay`) | Nguyễn Bá Duy (`HV01`) |
| 2 | `team01_c09_HV01_duy.zip` | `c09` | Private *(Ban đêm)* | `nhieu_bien` (**`dem`**) | Nguyễn Bá Duy (`HV01`) |
| 3 | `team01_c03_HV01_duy.zip` | `c03` | Private *(Pre-label)* | `giao_lo_co_den` (`ngay`) | Nguyễn Bá Duy (`HV01`) |
| 4 | `team01_c01_HV02_anh.zip` | `c01` | **Overlap 1** | `giao_lo_co_den` (`ngay`) | Hoàng Nhật Anh (`HV02`) |
| 5 | `team01_c04_HV02_anh.zip` | `c04` | Private | `vach_ro` (`ngay`) | Hoàng Nhật Anh (`HV02`) |
| 6 | `team01_c06_HV02_anh.zip` | `c06` | Private | `hem_vach_mo` (`ngay`) | Hoàng Nhật Anh (`HV02`) |
| 7 | `team01_c02_HV03_cuong.zip` | `c02` | **Overlap 2** | `hem_vach_mo` (`ngay`) | Nguyễn Đức Cường (`HV03`) |
| 8 | `team01_c05_HV03_cuong.zip` | `c05` | Private | `vach_ro` (`ngay`) | Nguyễn Đức Cường (`HV03`) |
| 9 | `team01_c07_HV03_cuong.zip` | `c07` | Private | `nhieu_bien` (`ngay`) | Nguyễn Đức Cường (`HV03`) |
| 10 | `team01_c02_HV04_hung.zip` | `c02` | **Overlap 2** | `hem_vach_mo` (`ngay`) | Phạm Mạnh Hùng (`HV04`) |
| 11 | `team01_c08_HV04_hung.zip` | `c08` | Private | `nhieu_bien` (`ngay`) | Phạm Mạnh Hùng (`HV04`) |
| 12 | `team01_c10_HV04_hung.zip` | `c10` | Private | `giao_lo_co_den` (`ngay`) | Phạm Mạnh Hùng (`HV04`) |

3. **Export:** Sau khi gán xong, vào **Menu → Export job dataset → Format: `CVAT for video 1.1` → Bỏ chọn `Save images`** và lưu file `.xml` vào thư mục `cvat_export/` theo đúng tên task (VD: `team01_c01_HV01_duy.xml`).
