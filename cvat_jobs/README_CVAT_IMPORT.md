# Hướng dẫn nạp 16 CVAT Job — Chia đều 100% cho 4 thành viên (Mỗi người 4 clip = 80 frame)

> **Khuyến nghị nhanh nhất:** Chạy `python scripts/run_lab20.py` → chọn **`[1]`** để tự động tạo Project + 16 Job + giao đúng 4 thành viên theo **Họ tên & Mã học viên** qua CVAT API. Nếu kéo thả thủ công, làm theo 3 bước dưới đây.

## Bước 1: Tạo 1 Project chung trên CVAT
1. Vào CVAT → **Projects** → **+ Create a new project** (`AI20K_Day20_RoadSVM_NhomX`).
2. Ở mục **Labels**, chuyển sang tab **Raw**, dán toàn bộ nội dung file `../cvat_labels_road_v0.json` → bấm **Submit**.
3. Khi phần tử đường bị xe máy/ô tô che khuất → bấm phím tắt **`Q`** để bật cờ **`occluded`**.

## Bước 2: Kéo thả 16 file `.zip` (Chia đều: mỗi người đúng 2 Overlap + 2 Clip riêng = 80 frame)

| Thành viên (Round 1) | 2 Overlap Clip *(Gán độc lập — không trao đổi)* | 2 Clip riêng | Tổng tải |
| :--- | :--- | :--- | :---: |
| **Nguyễn Bá Duy** *(+ Data Lead)* | `team_c01_duy.zip`, `team_c02_duy.zip` | `team_c03_duy.zip`, `team_c04_duy.zip` | **4 clip (80 frame)** |
| **Hoàng Nhật Anh** *(+ Pre-label & IAA Lead)* | `team_c01_nhatanh.zip`, `team_c02_nhatanh.zip` | `team_c05_nhatanh.zip`, `team_c06_nhatanh.zip` | **4 clip (80 frame)** |
| **Nguyễn Đức Cường** *(+ Reviewer R1)* | `team_c01_cuong.zip`, `team_c02_cuong.zip` | `team_c07_cuong.zip`, `team_c08_cuong.zip` | **4 clip (80 frame)** |
| **Phạm Mạnh Hùng** *(+ Guideline Owner R1)* | `team_c01_hung.zip`, `team_c02_hung.zip` | `team_c09_hung.zip`, `team_c10_hung.zip` | **4 clip (80 frame)** |

- **Tổng 8 clip riêng:** `c03` + `c04` + `c05` + `c06` + `c07` + `c08` + `c09` + `c10` = **8 clip (160 frame)**, chia đều **2 clip/người**.
- **Tổng 2 clip overlap:** `c01`, `c02` (**40 frame**), **cả 4 người cùng gán độc lập** → đo được **6 cặp IAA** mỗi clip (so sánh công bằng & giàu số liệu hơn).
- **Round 2 (Task 6 — Đổi vai lúc 11:50):** Chạy chọn **`[2]`** trong `run_lab20.py` để tạo 8 job Round 2 (mỗi người sửa lại các track bị ảnh hưởng trên `c01`, `c02` theo Guideline v1).

## Bước 3: Export & Chạy kiểm tra tự động
- Export mỗi task theo định dạng **`CVAT for video 1.1`**, bỏ tick *Save images* (hoặc chọn **`[4]`** trong `run_lab20.py` để script tự tải toàn bộ XML, kiểm lỗi QC 2, đo IAA 6 cặp và gộp 200 frame!).
