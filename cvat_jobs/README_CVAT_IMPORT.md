# Hướng dẫn nạp 12 CVAT Job trong 3 phút (Nhóm 4 thành viên)

## Bước 1: Tạo 1 Project chung trên CVAT (đỡ phải khai báo nhãn 12 lần)
1. Vào CVAT → **Projects** → **+ Create a new project**.
2. Đặt tên: `Day20_Road_SVM_NhomX` (thay `X` bằng số nhóm).
3. Ở mục **Labels**, chuyển sang tab **Raw**, copy toàn bộ nội dung file `../cvat_labels_road_v0.json` dán vào → bấm **Submit**.
   - Đã cài sẵn 5 lớp chính Road v2.0: `lane` (polyline), `drivable` (polygon), `traffic_light` (rectangle, `color` mutable=true để đổi màu theo frame không flicker), `traffic_sign` (rectangle, 5 nhóm QCVN 41), `crosswalk` (polygon).
   - Khi phần tử đường bị xe máy/ô tô che khuất → bấm phím tắt **`Q`** trong CVAT để bật cờ **`occluded`** chuẩn của CVAT!

## Bước 2: Tạo 12 Task (mỗi Task = 1 Job = 20 frame) bằng cách kéo thả file `.zip`
Vào Project vừa tạo → bấm **+ Create a new task** cho từng dòng trong bảng dưới đây, kéo thả đúng file `.zip` tương ứng trong thư mục `cvat_jobs/` (để mặc định **Sorting method: Lexicographical** để xếp đúng `001` → `020`), chọn **Assignee** đúng thành viên:

| STT | Tên Task CVAT | File `.zip` kéo thả | Loại | Người phụ trách (Round 1) |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `team_c01_duy` | `team_c01_duy.zip` | **Overlap 1** | **Nguyễn Bá Duy** *(độc lập)* |
| 2 | `team_c01_nhatanh` | `team_c01_nhatanh.zip` | **Overlap 1** | **Hoàng Nhật Anh** *(độc lập)* |
| 3 | `team_c02_duy` | `team_c02_duy.zip` | **Overlap 2** | **Nguyễn Bá Duy** *(độc lập)* |
| 4 | `team_c02_nhatanh` | `team_c02_nhatanh.zip` | **Overlap 2** | **Hoàng Nhật Anh** *(độc lập)* |
| 5 | `team_c03_duy` | `team_c03_duy.zip` | Clip riêng 1 *(Test Pre-label)* | **Nguyễn Bá Duy** |
| 6 | `team_c04_duy` | `team_c04_duy.zip` | Clip riêng 2 | **Nguyễn Bá Duy** |
| 7 | `team_c05_duy` | `team_c05_duy.zip` | Clip riêng 3 | **Nguyễn Bá Duy** |
| 8 | `team_c06_nhatanh` | `team_c06_nhatanh.zip` | Clip riêng 4 | **Hoàng Nhật Anh** |
| 9 | `team_c07_nhatanh` | `team_c07_nhatanh.zip` | Clip riêng 5 | **Hoàng Nhật Anh** |
| 10 | `team_c08_nhatanh` | `team_c08_nhatanh.zip` | Clip riêng 6 | **Hoàng Nhật Anh** |
| 11 | `team_c09_cuong` | `team_c09_cuong.zip` | Clip riêng 7 | **Nguyễn Đức Cường** |
| 12 | `team_c10_hung` | `team_c10_hung.zip` | Clip riêng 8 | **Phạm Mạnh Hùng** |

> **Round 2 (Task 6 — Đổi vai lúc 11:50):** Kéo thả lại 2 file `team_c01_duy.zip` và `team_c02_duy.zip` tạo 4 task Round 2 (`team_c01_cuong_r2`, `team_c01_hung_r2`, `team_c02_cuong_r2`, `team_c02_hung_r2`) cho **Cường** & **Hùng** gán độc lập theo Guideline v1 (hoặc nhân bản từ bản Round 1 rồi sửa các track bị ảnh hưởng).

## Bước 3: Quy tắc gán nhanh & Export chuẩn để chạy script `iaa_video`
- **Luôn chọn chế độ `Track`** (KHÔNG chọn `Shape`) khi vẽ để giữ 1 ID suốt 20 frame và bật nội suy tự động.
- Đặt keyframe tại frame `0, 4, 9, 14, 19` rồi kéo sửa frame nào lệch > 5 px.
- Khi xong: bấm **Actions → Export task dataset** → chọn định dạng **`CVAT for video 1.1`**, bỏ tick *Save images* → đổi tên file `annotations.xml` thành đúng tên task (VD: `team_c01_duy.xml`) bỏ vào thư mục `cvat_export/`.
