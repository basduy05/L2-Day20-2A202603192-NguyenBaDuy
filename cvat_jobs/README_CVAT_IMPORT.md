# Hướng dẫn nạp 12 CVAT Job — Chia đều 100% cho 4 thành viên (Mỗi người 3 clip = 60 frame)

> **Khuyến nghị nhanh nhất:** Chạy `python scripts/run_lab20.py` → chọn **`[1]`** để tự động tạo Project + 12 Job + giao đúng 4 thành viên theo **Họ tên & Mã học viên** qua CVAT API. Nếu kéo thả thủ công, làm theo 3 bước dưới đây.

## Bước 1: Tạo 1 Project chung trên CVAT
1. Vào CVAT → **Projects** → **+ Create a new project** (`AI20K_Day20_RoadSVM_NhomX`).
2. Ở mục **Labels**, chuyển sang tab **Raw**, dán toàn bộ nội dung file `../cvat_labels_road_v0.json` → bấm **Submit**.
3. Khi phần tử đường bị xe máy/ô tô che khuất → bấm phím tắt **`Q`** để bật cờ **`occluded`**.

## Bước 2: Kéo thả 12 file `.zip` (Chia đều: mỗi người đúng 1 Overlap + 2 Clip riêng = 60 frame)

| Thành viên (Round 1) | 1 Overlap Clip *(2 người/clip để check IAA)* | 2 Clip riêng | Tổng tải |
| :--- | :--- | :--- | :---: |
| **Nguyễn Bá Duy** *(+ Data Lead)* | `team_c01_duy.zip` *(Cặp 1: Duy ↔ Nhật Anh)* | `team_c03_duy.zip`, `team_c04_duy.zip` | **3 clip (60 frame)** |
| **Hoàng Nhật Anh** *(+ Pre-label & IAA Lead)* | `team_c01_nhatanh.zip` *(Cặp 1: Duy ↔ Nhật Anh)* | `team_c05_nhatanh.zip`, `team_c06_nhatanh.zip` | **3 clip (60 frame)** |
| **Nguyễn Đức Cường** *(+ Reviewer R1)* | `team_c02_cuong.zip` *(Cặp 2: Cường ↔ Hùng)* | `team_c07_cuong.zip`, `team_c08_cuong.zip` | **3 clip (60 frame)** |
| **Phạm Mạnh Hùng** *(+ Guideline Owner R1)* | `team_c02_hung.zip` *(Cặp 2: Cường ↔ Hùng)* | `team_c09_hung.zip`, `team_c10_hung.zip` | **3 clip (60 frame)** |

- **Tổng 8 clip riêng:** `c03`–`c10` (**160 frame**), chia đều **2 clip/người**.
- **Tổng 2 clip overlap:** `c01` (**Duy ↔ Nhật Anh**) & `c02` (**Cường ↔ Hùng**) = **40 frame** — mỗi clip overlap do **đúng 2 người làm độc lập để check IAA**, giúp tải mỗi bạn giảm xuống còn **60 frame** (rất nhẹ trong 30 phút!).
- **Round 2 (Task 6 — Đổi vai & Đổi chéo overlap lúc 11:50):** Chạy chọn **`[2]`** trong `run_lab20.py` để tạo 4 job Round 2: **Duy ↔ Nhật Anh** sang sửa `c02`, **Cường ↔ Hùng** sang sửa `c01` theo Guideline v1 (mỗi người chỉ làm 1 clip = 20 frame, hoàn toàn khách quan!).

## Bước 3: Export & Chạy kiểm tra tự động
- Export mỗi task theo định dạng **`CVAT for video 1.1`**, bỏ tick *Save images* (hoặc chọn **`[4]`** trong `run_lab20.py` để script tự tải toàn bộ XML, kiểm lỗi QC 2, đo IAA cho cả 2 cặp `c01` & `c02` và gộp 200 frame!).
