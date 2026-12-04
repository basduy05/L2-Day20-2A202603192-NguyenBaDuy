# Kế Hoạch Thực Chiến & Phân Công 4 Thành Viên — Lab Ngày 20: Xưởng Nhãn Video Road/SVM

> **Khóa học:** AI20K K5 · L2–L3 · Ngày 20 · **Thời lượng:** 09:30 – 13:00 (210 phút)  
> **Mã nhóm:** `team01` · **Thành viên (4 người):** Nguyễn Bá Duy (`HV01`) · Hoàng Nhật Anh (`HV02`) · Nguyễn Đức Cường (`HV03`) · Phạm Mạnh Hùng (`HV04`)  
> **Chuẩn đối chiếu:** Bám sát tài liệu gốc `Lab_Day_20.html` (Mục 1–11), cấu hình 5 nhãn gọn [cvat_labels_road_v0.json](cvat_labels_road_v0.json) & [GUIDELINE.md](GUIDELINE.md).  
> **Quy mô dữ liệu:** 10 clip × 20 frame (`4 giây @ 5 fps`, rộng `1280 px`, `team01_cXX_%03d.jpg`) = **200 frame** (100% giao thông Hà Nội: **9 clip ban ngày + 1 clip ban đêm `c09`**).  
> **Khối lượng gán nhãn:** Chia đều **3 clip = 60 frame/người** ở Round 1 (mỗi overlap clip 2 người check chéo độc lập) + **1 clip = 20 frame/người** đổi chéo overlap ở Round 2.

---

> [!WARNING]
> **KIỂM TRA SỐNG CÒN TRƯỚC MỐC COACH DUYỆT 10:05 (`QCD-25` — Lỗi Nặng)**
> 1. **Giấy phép Creative Commons (`CC BY`) & URL gốc:** Đề bài cấm tuyệt đối video YouTube giấy phép chuẩn (*Standard YouTube License*). Trước khi gán, nhóm **bắt buộc** điền URL YouTube gốc của clip ban đêm `c09` (`Driving Hanoi 4K - Night Drive - Vietnam`) và xác minh giấy phép **CC BY** của cả `Pm75pYEMQEs` lẫn video ban đêm trong [sources.csv](sources.csv). Nếu không phải CC BY, thay bằng video tự quay (không lái xe, kẹp cố định, quay ngang) hoặc dashcam người thân có đồng ý nội bộ trước **10:05** — sau 10:05 thiếu nguồn dẫn tới **`QCD-25` → Hold**, nguồn cấm → **loại clip**.
> 2. **Quy tắc "10 video khác nhau, mỗi video chỉ lấy 1 đoạn":** Bộ hiện tại gồm 2 video nguồn khác nhau (`Pm75pYEMQEs` ban ngày + video ban đêm `Captures`). Nhóm xác nhận với Coach ở Kickoff (09:30–09:40) hoặc gom thêm video tự quay/dashcam/CC BY mà 4 thành viên mang theo trong 7 phút đầu Task 0.
> 3. **Quy tắc xử lý nếu trễ mốc 10:05:** Lúc 10:05 có **≥ 8 clip hợp lệ** (vẫn giữ đủ 2 overlap clip) → làm tiếp và ghi rõ vào `decision.md`. Có **< 8 clip** → nhận gói dự phòng của Coach (**trần 3/10 điểm** thu thập dữ liệu). **Sau 10:05 không thu thập thêm và không đổi clip.**

---

## Mục lục

1. [Phân vai nhóm 4 người (Chia đều 60 frame/người) & Cơ chế đổi vai Round 1 ↔ Round 2](#1-phân-vai-nhóm-4-người-chia-đều-60-framengười--cơ-chế-đổi-vai-round-1--round-2)
2. [Bộ 10 Clip Hà Nội (200 Frame · Có clip ban đêm `c09` · `QCD-27: 0 lỗi`)](#2-bộ-10-clip-hà-nội-200-frame--có-clip-ban-đêm-c09--qcd-27-0-lỗi)
3. [Phạm vi 5 lớp nhãn chính (`cvat_labels_road_v0.json`)](#3-phạm-vi-5-lớp-nhãn-chính-cvat_labels_road_v0json)
4. [Kịch bản thực chiến chuẩn theo từng khung giờ (09:30 – 13:00 · 210 phút)](#4-kịch-bản-thực-chiến-chuẩn-theo-từng-khung-giờ-0930--1300--210-phút)
5. [Cây thư mục nộp đủ 8 hạng mục & Bảng chạy 6 Script lớp + Script CVAT nhóm](#5-cây-thư-mục-nộp-đủ-8-hạng-mục--bảng-chạy-6-script-lớp--script-cvat-nhóm)
6. [Chuẩn chất lượng: IAA, Phiếu QC 2 mở rộng, Form CR, Edge Case Registry & Luật Quyết định](#6-chuẩn-chất-lượng-iaa-phiếu-qc-2-mở-rộng-form-cr-edge-case-registry--luật-quyết-định)
7. [Rubric 100 điểm + Điểm cộng Present (+10) + Bẫy trừ điểm & Xử lý sự cố](#7-rubric-100-điểm--điểm-cộng-present-10--bẫy-trừ-điểm--xử-lý-sự-cố)
8. [Bộ Template chuẩn (Không điền số liệu giả — Copy & điền kết quả thật)](#8-bộ-template-chuẩn-không-điền-số-liệu-giả--copy--điền-kết-quả-thật)
9. [Ôn tập nhanh Exit Ticket (7đ) & Retro (3đ)](#9-ôn-tập-nhanh-exit-ticket-7đ--retro-3đ)

---

## 1. Phân vai nhóm 4 người (Chia đều 60 frame/người) & Cơ chế đổi vai Round 1 ↔ Round 2

Để vừa đảm bảo **đủ 4 vai điều hành** (`Data lead`, `Annotator`, `Reviewer`, `Guideline owner`) và **đổi vai hoàn toàn ở Round 2** theo `Lab_Day_20.html`, vừa giữ tải gán nhãn **công bằng 100% (3 clip = 60 frame/người)** giúp chất lượng cao trong 30 phút:
- **2 Overlap Clip khó nhất (`c01`, `c02` — 40 frame):** Chia thành **2 cặp check chéo độc lập** để đo IAA cho cả 2 overlap clip:
  - **Cặp Overlap 1 (`c01` — `giao_lo_co_den`):** **Nguyễn Bá Duy ↔ Hoàng Nhật Anh** (mỗi người 1 task riêng, không trao đổi cho đến Task 5).
  - **Cặp Overlap 2 (`c02` — `hem_vach_mo`):** **Nguyễn Đức Cường ↔ Phạm Mạnh Hùng** (mỗi người 1 task riêng, không trao đổi cho đến Task 5).
- **8 Clip riêng (`c03`–`c10` — 160 frame):** Mỗi người nhận đúng **2 clip riêng (40 frame)** → tổng Round 1 là **3 clip = 60 frame/người** (12 Job CVAT). Riêng **Nguyễn Bá Duy** phụ trách **`c01` (Overlap 1) + `c09` (clip ban đêm) + `c03` (giao lộ test Pre-label) = 60 frame**.
- **Round 2 (Task 6 · 11:50–12:10 — Đổi vai & Đổi chéo cặp Overlap):**
  - **Duy & Nhật Anh** đổi chéo sang sửa độc lập **`c02`** theo `v1` (20f/người) — **Cường** (không gán `c02` ở R2) chốt **`team01_c02_gold.xml`**.
  - **Cường & Hùng** đổi chéo sang sửa độc lập **`c01`** theo `v1` (20f/người) — **Duy** (Reviewer R2, không gán `c01` ở R2) chốt **`team01_c01_gold.xml`**, chấm mẫu QC 2 ≥ 60 nhãn & viết `decision.md`.
  - **Nhật Anh** sang vai **Guideline Owner R2** (`guideline_v1.pdf`, `changelog.md` gắn mã CR, đo IAA `v0 → v1` & `gold_compare`).
  - *(Lưu ý khi trình bày với Coach: nêu rõ IAA được tính riêng trên từng cặp độc lập cho `c01` và `c02` rồi tổng hợp chung cho nhóm, đồng thời Round 2 đổi chéo hoàn toàn cặp người gán giữa `c01` ↔ `c02`.)*

```mermaid
flowchart LR
    subgraph R1["Round 1 (09:30 – 11:50) · 12 Job CVAT · Chia đều 3 clip = 60 frame/người"]
        D1["Nguyễn Bá Duy (HV01)\nAnnotator + Data Lead\nc01 (OV1) + c09 đêm, c03 (60f)"]
        A1["Hoàng Nhật Anh (HV02)\nAnnotator + Pre-label & IAA\nc01 (OV1) + c04, c06 (60f)"]
        C1["Nguyễn Đức Cường (HV03)\nAnnotator + Reviewer R1\nc02 (OV2) + c05, c07 (60f)"]
        H1["Phạm Mạnh Hùng (HV04)\nAnnotator + Guideline Owner R1\nc02 (OV2) + c08, c10 (60f)"]
    end

    subgraph R2["Round 2 — Đổi vai & Đổi chéo Overlap (11:50 – 12:10) · 4 Job · 20f/người"]
        D2["Nguyễn Bá Duy (HV01)\nReviewer R2 + sửa c02\nChốt c01_gold + QC2 ≥60 + Memo"]
        A2["Hoàng Nhật Anh (HV02)\nGuideline Owner R2 + sửa c02\nv1 + Changelog + IAA v1 + gold_compare"]
        C2["Nguyễn Đức Cường (HV03)\nAnnotator R2 + Gold Lead c02\nSửa c01 + Chốt c02_gold"]
        H2["Phạm Mạnh Hùng (HV04)\nAnnotator R2 + 5 Slide Present\nSửa c01 + Biên tập present.pdf"]
    end

    D1 --> D2
    A1 --> A2
    C1 --> C2
    H1 --> H2
```

### Bảng phân công chi tiết cho 4 thành viên (`team_config.json`)

| Thành viên (Mã HV) | Vai Round 1 (09:30–11:50) | Clip Round 1 *(60f/người)* | Vai Round 2 (11:50–12:10) | Clip Round 2 *(20f/người)* | Sản phẩm & Trách nhiệm chính |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **Nguyễn Bá Duy** (`HV01_duy`) | **Annotator + Data Lead** | `c01` *(OV1)*<br>`c09` *(ban đêm)*, `c03`<br>**= 3 clip (60f)** | **Reviewer R2** | `c02`<br>**= 1 clip (20f)** | • **R1:** Giữ `sources.csv`, 200 frame, `contact_sheet.jpg`, chạy `check_dataset`, tạo task CVAT, trả lời Coach lúc 10:05; gán `c01`, `c09` (đêm), `c03`.<br>• **R2:** Sửa độc lập `c02` theo v1; so bản R2 của Cường & Hùng chốt `team01_c01_gold.xml`; chấm mẫu **≥ 60 nhãn** clip riêng vào `qc2_sheet.csv`; kiểm `QCD-25..27`; viết `decision.md` (5 dòng).<br>• **Present:** Slide 1 (Dữ liệu & Pre-label, 50s) + Slide 5 (Quyết định & bài học, 45s). |
| **Hoàng Nhật Anh** (`HV02_anh`) | **Annotator + Pre-label & IAA** | `c01` *(OV1)*<br>`c04`, `c06`<br>**= 3 clip (60f)** | **Guideline Owner R2** | `c02`<br>**= 1 clip (20f)** | • **R1:** Chạy Pre-label trên `c03`, đếm 10 track đầu (`prelabel_acceptance`), viết `prelabel_report.md`; gán `c01`, `c04`, `c06`; đo IAA v0 (`iaa_video`) cho cả cặp `c01` (Duy↔Nhật Anh) và cặp `c02` (Cường↔Hùng).<br>• **R2:** Sửa độc lập `c02` theo v1; cập nhật `guideline_v1.pdf` + `changelog.md` gắn mã CR từng dòng; đo IAA v1 (`v0 → v1`) & `gold_compare`; kiểm `QCD-26` trên slide.<br>• **Present:** Slide 3 (Đồng thuận `v0 → v1`, 55s). |
| **Nguyễn Đức Cường** (`HV03_cuong`) | **Annotator + Reviewer R1** | `c02` *(OV2)*<br>`c05`, `c07`<br>**= 3 clip (60f)** | **Annotator R2 + Gold Lead `c02`** | `c01`<br>**= 1 clip (20f)** | • **R1:** Kiểm `contact_sheet.jpg`; gán `c02`, `c05`, `c07`; kiểm chéo clip riêng của nhóm bằng `check_tracks` (ghi mã lỗi QC); dẫn phân loại bất đồng A–D Task 5; chụp & **làm mờ biển số/mặt người/GPS** cho ảnh CR.<br>• **R2:** Sửa độc lập `c01` theo v1; so bản R2 của Duy & Nhật Anh chốt **`team01_c02_gold.xml`**.<br>• **Present:** Slide 4 (2 edge case + Form CR, 50s). |
| **Phạm Mạnh Hùng** (`HV04_hung`) | **Annotator + Guideline Owner R1** | `c02` *(OV2)*<br>`c08`, `c10`<br>**= 3 clip (60f)** | **Annotator R2 + 5 Slide Present** | `c01`<br>**= 1 clip (20f)** | • **R1:** Viết `guideline_v0.pdf` (1 trang), quản lý Drive/Sheet/tên file nhóm; gán `c02`, `c08`, `c10`; tổng hợp `edge_cases.csv` (≥ 5 ca) & gửi **≥ 3 Google Form CR**; theo dõi Coach duyệt.<br>• **R2:** Sửa độc lập `c01` theo v1; biên tập `present.pdf` (đủ 5 slide chuẩn Task 7).<br>• **Present:** Slide 2 (Quy trình & đổi vai, 40s). |

---

## 2. Bộ 10 Clip Hà Nội (200 Frame · Có clip ban đêm `c09` · `QCD-27: 0 lỗi`)

Tất cả 10 clip đã được trích xuất sẵn vào `frames/c01/`…`frames/c10/` theo chuẩn **`1280×720`**, **`5 fps`**, đặt tên **`team01_cXX_%03d.jpg`**, **0 frame trùng lặp**, xem trực quan tại [contact_sheet.jpg](contact_sheet.jpg) và đóng gói thành **12 file `.zip` Round 1** (3 file/người) trong `cvat_jobs/`.

- **Đủ 4 loại cảnh bắt buộc + khuyến nghị ban đêm:** `giao_lo_co_den`: **3** (`c01`, `c03`, `c10`) · `vach_ro`: **2** (`c04`, `c05`) · `hem_vach_mo`: **2** (`c02`, `c06`) · `nhieu_bien`: **3** (`c07`, `c08`, `c09`) · Điều kiện **`dem`**: **1** (`c09`).

| Clip ID | Vai trò | Video nguồn (`sources.csv`) | `start_time` | Loại cảnh | Điều kiện | Mô tả thực tế | Người gán R1 *(60f/người)* |
| :---: | :---: | :--- | :---: | :--- | :---: | :--- | :--- |
| **`c01`** | **Overlap 1** *(Cặp 1)* | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:10:35` | `giao_lo_co_den` | `ngay` | Ngã tư lớn đông xe máy (Grab) + ô tô cắt ngang + đèn tín hiệu + crosswalk | **Duy ↔ Nhật Anh** *(độc lập)* |
| **`c02`** | **Overlap 2** *(Cặp 2)* | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:07:43` | `hem_vach_mo` | `ngay` | Phố nội đô vạch mờ/mất vạch + xe máy & xe buýt che sát hai bên | **Cường ↔ Hùng** *(độc lập)* |
| **`c03`** | Clip riêng *(Test Pre-label)* | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:02:45` | `giao_lo_co_den` | `ngay` | Giao lộ rộng đang di chuyển có đèn tín hiệu + crosswalk | **Nguyễn Bá Duy** |
| **`c04`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:00:33` | `vach_ro` | `ngay` | Cầu/đại lộ Vành đai 2.5: vạch vàng đôi tim đường + vạch trắng đứt rõ | **Hoàng Nhật Anh** |
| **`c05`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:01:30` | `vach_ro` | `ngay` | Đường vạch rõ + crosswalk + dải phân cách mép đỏ trắng | **Nguyễn Đức Cường** |
| **`c06`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:04:50` | `hem_vach_mo` | `ngay` | Nút giao/đoạn cua rộng không kẻ vạch + xe buýt/taxi/xe máy cắt ngang | **Hoàng Nhật Anh** |
| **`c07`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:05:20` | `nhieu_bien` | `ngay` | Cụm biển cấm & biển hiệu lệnh QCVN 41 bên trái + vạch làn đứt | **Nguyễn Đức Cường** |
| **`c08`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:08:40` | `nhieu_bien` | `ngay` | Gầm cầu vượt bóng râm + cụm biển báo QCVN 41 + đèn + xe che vạch vàng | **Phạm Mạnh Hùng** |
| **`c09`** | Clip riêng *(Ban đêm)* | `Driving Hanoi 4K - Night Drive - Vietnam.mp4` | `00:00:17` | `nhieu_bien` | **`dem`** | Đường phố Hà Nội ban đêm: giá long môn biển chỉ dẫn + biển cấm QCVN 41 + vạch làn + xe máy *(vùng không gán: logo YouTube nhỏ góc dưới phải)* | **Nguyễn Bá Duy** |
| **`c10`** | Clip riêng | `POV Driving in Hanoi Ring Road 2.5 in 4K.mp4` | `00:00:04` | `giao_lo_co_den` | `ngay` | Ngã tư đầu tuyến có đèn tín hiệu + ô tô/xe máy di chuyển + vạch làn | **Phạm Mạnh Hùng** |

> **Lệnh cắt chuẩn `Lab_Day_20.html` nếu nhóm bổ sung thêm video mới trước 10:05:**
> ```powershell
> ffmpeg -y -ss 00:00:17 -i "raw/v09_night.mp4" -vf "fps=5,scale=1280:-2" -frames:v 20 -q:v 2 "frames/c09/team01_c09_%03d.jpg"
> (Get-ChildItem "frames/c09/*.jpg").Count  # Bắt buộc ra 20
> ```
> *Nếu tải video Creative Commons mới từ YouTube:* kiểm tra và ghi giấy phép vào `sources.csv` **trước**, rồi mới tải bằng `yt-dlp -f "bv*[height<=1080]" -o raw/vXX.mp4 URL`.

---

## 3. Phạm vi 5 lớp nhãn chính (`cvat_labels_road_v0.json`)

Theo Mục 3 `Lab_Day_20.html`, Road v2.0 có 9 lớp phần tử đường (`lane`, `road_curb`, `crosswalk`, `drivable`, `traffic_light`, `traffic_sign`, `stop_line`, `road_arrow`, `road_text`) và **mỗi nhóm chọn 4–5 lớp chính có lý do**. Nhóm chọn đúng **5 lớp trọng tâm gọn nhẹ** trong [cvat_labels_road_v0.json](cvat_labels_road_v0.json) (khớp [GUIDELINE.md](GUIDELINE.md)):

| Lớp (`cvat_labels_road_v0.json`) | Hình học | Thuộc tính | Ghi chú Video |
| :--- | :---: | :--- | :--- |
| `lane` | `polyline` | `style` (`solid/dashed/double/other`) · `color` (`white/yellow`) | Cố định theo track (`mutable=false`) |
| `drivable` | `polygon` | *(Không có thuộc tính tùy chỉnh)* | Mặt đường nhìn thấy xe chạy được |
| `traffic_light` | `rectangle` | `color` (`red/yellow/green/off/unknown`, **`mutable=true`**) | Đổi đúng frame đèn đổi màu thật |
| `traffic_sign` | `rectangle` | `category` (`prohibitory/warning/mandatory/indication/auxiliary`) | Cố định theo track |
| `crosswalk` | `polygon` | *(Không có thuộc tính tùy chỉnh)* | 1 polygon bao cụm vạch qua đường |

- **Không gán:** Xe máy, ô tô, xe tải, xe buýt, người đi bộ, xe đạp (chỉ bật cờ `occluded` của CVAT lên phần tử đường bị chúng che). Tạm không gán `road_curb`, `stop_line`, `road_arrow`, `road_text` ở v0.
- **Không tự áp đặt ngưỡng chưa duyệt:** Không đưa các mốc tự bịa (`15 px`, `30 px`, `che ≤ 4 frame`, `vạch mờ > 70%`) vào v0; mọi ngưỡng định lượng cần chốt phải đưa qua **Google Form CR** có bằng chứng để Coach duyệt ở Task 5.

---

## 4. Kịch bản thực chiến chuẩn theo từng khung giờ (09:30 – 13:00 · 210 phút)

### 09:30 – 09:40 (10') · Kickoff
- **Duy (Data Lead):** Trình nhanh nguồn dữ liệu hiện có (gồm clip ban đêm `c09` + các video tự quay/dashcam/CC BY nhóm mang theo); xác nhận ngay với Coach về giấy phép `CC BY` và quy tắc 10 video khác nhau.
- **Cả nhóm:** Chốt vai Round 1 (Mục 1), mở sẵn CVAT (`http://localhost:8080/projects/12` hoặc CVAT lớp), Drive nhóm, Google Sheet & Google Form lớp.
- **4 quy tắc vàng của buổi:** (1) Mọi quyết định quy tắc phải ghi lại; (2) Không sửa guideline bằng lời nói — mọi thay đổi đi qua Form CR (`−5đ` nếu vi phạm); (3) Mọi kết luận phải có số liệu cụ thể (`−5đ/lỗi`, tối đa `−10đ`); (4) Clip chưa có nguồn hợp lệ thì chưa đưa vào CVAT.

### 09:40 – 10:05 (25') · Task 0 — Thu thập, chuẩn hóa 200 frame & tạo Task CVAT `[GATE 10:05]`
- **09:40 – 09:47 (7') Gom & lọc:** Nếu cần bổ sung để đủ 10 video khác nhau, gom vào `raw/v01.mp4…v10.mp4`. Loại ngay video quay dọc, tua nhanh, rung mạnh, logo > 10%, camera quay người trong xe, cảnh tai nạn, hoặc **quay khi người quay đang lái xe (`0/10đ` thu thập)**. Tìm thêm video Creative Commons tối đa 7 phút.
- **09:47 – 09:53 (6') Chọn đoạn:** Mỗi video lấy đúng 1 đoạn 4 giây nhìn rõ mặt đường ở nửa dưới hình, ghi `start_time`, kiểm đủ 4 loại cảnh bắt buộc + ≥ 1 clip `dem` (`c09`), chốt 2 overlap clip khó nhất (`c01` giao lộ có đèn, `c02` vạch mờ/xe máy che).
- **09:53 – 10:00 (7') Cắt frame & Contact sheet:** **Duy** kiểm tra/xuất đủ 10 clip × 20 frame (`1280 px`, `team01_cXX_%03d.jpg`) và `contact_sheet.jpg` (`make_clips`). **Cường** soi nhanh `contact_sheet.jpg` loại đoạn mờ/chói/tĩnh.
- **10:00 – 10:05 (5') Điền nguồn & Tạo 12 task CVAT:**
  - **Duy + Hùng:** Hoàn tất đủ 12 cột [sources.csv](sources.csv), upload `frames/`, `sources.csv`, `contact_sheet.jpg` lên Drive nhóm, chạy `check_dataset` (pass `QCD-25`, `QCD-27`).
  - **Duy:** Chạy `python scripts/cvat_auto_assign.py --round 1 --sync-labels` tạo đủ 12 task CVAT chia đều 3 clip = 60f/người (`c01` cho Duy & Nhật Anh; `c02` cho Cường & Hùng; 8 clip riêng mỗi người 2 clip).
- **Mốc Coach kiểm 10:05:** Duy trình bày `sources.csv`, `frames/`, `contact_sheet.jpg`, trả lời câu hỏi: *"Nguồn & giấy phép ở đâu? Nhóm đã loại clip nào, vì sao?"*

### 10:05 – 10:20 (15') · Task 1 — Guideline v0 (1 trang) & Gán thử 3 frame
- **10:05 – 10:10 (5'):** Cả nhóm xem [contact_sheet.jpg](contact_sheet.jpg), thống nhất **5 lớp chính** (Mục 3) kèm số liệu đếm loại cảnh trên 10 clip và lý do tạm bỏ 4 lớp còn lại.
- **10:10 – 10:15 (5'):** **Hùng (Guideline Owner R1)** hoàn thiện `guideline_v0.pdf` đúng **1 trang** từ [guideline_v0.md](guideline_v0.md): đủ 5 lớp & thuộc tính, 5 quy tắc video, vùng không gán (gồm logo YouTube góc dưới phải ở `c09`), và danh sách ca chưa rõ.
- **10:15 – 10:20 (5'):** **Duy, Nhật Anh, Cường** mỗi người gán thử **1 frame khác nhau** trong CVAT theo v0 (thử cả frame khó ở `c01`/`c02`/`c09`) → ghi ngay ít nhất **3 dòng có clip/frame thật** vào `edge_cases.csv`.

### 10:20 – 10:35 (15') · Task 2 — Chọn, chạy & đánh giá Pre-label trên `c03`
- **10:20 – 10:27 (7'):** **Nhật Anh** chọn và chạy model pre-label (VD: `YOLOv8` COCO cho `traffic_light`, `YOLOP`/`SegFormer` cho `lane`/`drivable`) trên clip riêng có giao lộ **`c03`** (20 frame) rồi import vào CVAT. *Nếu model lỗi/thiếu GPU:* dùng ngay **pre-label dự phòng của lớp** và ghi rõ *"dự phòng"* trong `prelabel_report.md`.
- **10:27 – 10:33 (6'):** **Nhật Anh + Duy + Cường** kiểm tra **10 track đầu tiên** trong CVAT và chạy `prelabel_acceptance` đếm rõ 4 loại: **Giữ (accept) / Sửa (edit) / Xoá (delete) / Bỏ sót (missed)** + **số ID switch trước khi sửa**.
- **10:33 – 10:35 (2'):** **Nhật Anh** hoàn thiện `prelabel_report.md` (model nào cho lớp nào, bảng số liệu 10 track đầu, **3 chỗ model bỏ sót trên đường Hà Nội**, chốt dùng pre-label nào cho Round 1 kèm **2 dòng lý do**). **Hùng** ghi 3 chỗ bỏ sót đó vào `edge_cases.csv`.

### 10:35 – 11:05 (30') · Task 3 — Round 1: Gán nhãn độc lập (60 frame/người)
> **Nguyên tắc bắt buộc:** Cặp `c01` (**Duy ↔ Nhật Anh**) và cặp `c02` (**Cường ↔ Hùng**) tuyệt đối không trao đổi hay nhìn màn hình nhau cho đến Task 5. **Làm overlap clip trước**, rồi mới làm 2 clip riêng (~5–6 phút/clip dùng Track + Keyframe + Nội suy). Mỗi người ghi nhớ **≥ 2 chỗ đã sửa pre-label** (tránh bẫy đồng thuận cao giả tạo `F1 > 0.95`).

- **Nguyễn Bá Duy (`HV01`):** `c01` *(OV1)* (10:35–10:44) → `c09` *(ban đêm)*, `c03` (10:44–11:03) → Export **CVAT for video 1.1** (`team01_c01_HV01_duy.xml`, `team01_c09_HV01_duy.xml`, `team01_c03_HV01_duy.xml`).
- **Hoàng Nhật Anh (`HV02`):** `c01` *(OV1)* (10:35–10:44) → `c04`, `c06` (10:44–11:03) → Export XML 1.1 (`team01_c01_HV02_anh.xml`…).
- **Nguyễn Đức Cường (`HV03` — Reviewer R1):** `c02` *(OV2)* (10:35–10:44) → `c05`, `c07` (10:44–10:57) → Export XML 1.1 → **Kiểm chéo clip riêng** và chạy `check_tracks` ghi lỗi mã QC (10:57–11:05).
- **Phạm Mạnh Hùng (`HV04` — Guideline Owner R1):** `c02` *(OV2)* (10:35–10:44) → `c08`, `c10` (10:44–10:57) → Export XML 1.1 → Rà tên file trong `cvat_export/`, chuẩn bị khung Slide 1–2 và `edge_cases.csv` / Form CR (10:57–11:05).
- *Nếu trễ quá 5 phút:* Bớt clip riêng cuối của mỗi người, **tuyệt đối không bớt Task 4, Task 5 và không bao giờ bớt 2 overlap clip (`c01`, `c02`)**.

### 11:05 – 11:20 (15') · Task 4 — Đo đồng thuận v0 (IAA v0)
- **11:05 – 11:12 (7'):** **Nhật Anh** chạy `iaa_video` (hoặc `python scripts/cvat_export_merge_check.py --local`) đo đồng thuận trên **cả 2 overlap clip** (`c01`: Duy vs Nhật Anh; `c02`: Cường vs Hùng) → xuất đủ 5 chỉ số: **F1 theo lớp (`IoU ≥ 0.5`), Độ lệch polyline (px), Cohen's kappa, ID switch, Flicker**.
- **11:12 – 11:20 (8'):** **Nhật Anh** điền dòng v0 vào tab **"Bảng đồng thuận"** trong Google Sheet lớp (ghi rõ loại cảnh của `c01` = `giao_lo_co_den`, `c02` = `hem_vach_mo`) và cập nhật `iaa_report.md`. **Cường + Hùng** chốt **3 điểm đồng thuận thấp nhất** để xử lý ở Task 5.

### 11:20 – 11:30 (10') · Nghỉ giữa buổi

### 11:30 – 11:50 (20') · Task 5 — Xử lý bất đồng, Edge-case Log & Google Form CR
- **11:30 – 11:38 (8') Phân loại bất đồng:** **Cường** dẫn nhóm mở song song 2 bản của cặp `c01` và cặp `c02` tại 3 điểm yếu nhất, xếp đúng 4 loại:
  - **(A) Một người gán sai:** Sửa nội bộ, **không gửi Form CR** (Coach sẽ Reject).
  - **(B) Quy tắc chưa rõ, hiểu theo 2 cách:** Lập Form CR đề xuất quy tắc cụ thể, kiểm tra được.
  - **(C) Hình quá mờ/khó, "không gán" cũng đúng:** Lập Form CR chốt ranh giới xử lý.
  - **(D) Lỗi dữ liệu** (chữ in, chói đèn đêm, kính bẩn, frame trùng): **Duy** ghi vào cột `note` của `sources.csv` và thêm vào vùng không gán (**không đổi clip**).
- **11:38 – 11:44 (6') Bằng chứng & Gửi Form CR:**
  - **Cường:** Chụp ảnh bằng chứng (`clip + frame`) và **làm mờ 100% biển số xe, mặt người nhìn rõ, che GPS** (`QCD-26`).
  - **Hùng:** Hoàn thiện `edge_cases.csv` (**≥ 5 ca**) và gửi **≥ 3 Google Form CR** đúng đủ 10 cột (Mục 6.2).
- **11:44 – 11:50 (6') Coach duyệt & Cập nhật:** Theo dõi phản hồi Coach trên Sheet (`Approve` / `Reject` / `Need info`). Nếu dính `Need info` → bổ sung ngay clip/frame, quy tắc cụ thể và ảnh hưởng số track để đạt **≥ 1–3 Form `Approve`**. Tra cứu thêm các ca đã duyệt trên tab **Edge Case Registry chung** của lớp.

### 11:50 – 12:10 (20') · Task 6 — ĐỔI VAI & ĐỔI CHÉO OVERLAP, Round 2, Phiếu QC 2 & Quyết định
> **ĐỔI VAI & ĐỔI CHÉO:** `Duy` (Reviewer R2) & `Nhật Anh` (Guideline Owner R2) sửa độc lập **`c02`** · `Cường` (Gold Lead `c02`) & `Hùng` (Slide Lead) sửa độc lập **`c01`**

- **11:50 – 11:58 (8') Round 2 (20f/người) & Cập nhật v1:**
  - **Nhật Anh:** Hoàn thiện `guideline_v1.pdf` + `changelog.md` (**mỗi dòng thay đổi ghi kèm mã `CR-...` đã duyệt**) và sửa độc lập `c02` theo v1 → `team01_c02_HV02_anh_r2.xml`.
  - **Duy:** Sửa độc lập `c02` theo v1 → `team01_c02_HV01_duy_r2.xml`, sau đó lấy mẫu **≥ 60 nhãn** từ các clip riêng (`c03`–`c10`) kiểm theo **Phiếu QC 2 mở rộng** (`QC1-01..12`, `QC2-13..20`, `QCV-21..24`, `QCD-25..27`) vào `qc2_sheet.csv` và chạy `check_dataset`.
  - **Cường & Hùng:** Sửa **độc lập** `c01` theo v1 → `team01_c01_HV03_cuong_r2.xml`, `team01_c01_HV04_hung_r2.xml`.
- **11:58 – 12:06 (8') Chốt Team-Gold chéo & Đo IAA v1:**
  - **Duy:** So bản R2 của Cường & Hùng để chốt **`team01_c01_gold.xml`**; chạy `check_tracks` kiểm tra lỗi video.
  - **Cường:** So bản R2 của Duy & Nhật Anh để chốt **`team01_c02_gold.xml`**.
  - **Nhật Anh:** Chạy `iaa_video` đo **IAA v1** trên cùng 2 overlap clip → điền bảng **`v0 → v1`** vào Sheet lớp & `iaa_report.md`; chạy `gold_compare` so các bản với `team-gold`.
- **12:06 – 12:10 (4') Quyết định & Memo 5 dòng:** **Duy + Nhật Anh** áp đúng **5 bước Luật Quyết định** (Mục 6.4) từ số liệu thật → **Duy** viết `decision.md` đúng mẫu 5 dòng.

### 12:10 – 12:20 (10') · Task 7 — Hoàn thiện khuôn 5 Slide Present
- **Hùng:** Ráp số liệu thật vào đúng **5 slide chuẩn `Lab_Day_20.html`** (mỗi slide vài dòng + 1 bảng/biểu đồ nhỏ):
  1. **Slide 1 — Dữ liệu & Pre-label:** Nguồn 10 clip (tự quay / dashcam / CC BY), 4 loại cảnh + clip ban đêm `c09`, clip đã loại; model pre-label đã dùng, tỉ lệ giữ / sửa / xoá / bỏ sót.
  2. **Slide 2 — Quy trình & Phân vai:** Chia đều 60f/người ở Round 1 và cơ chế đổi vai + đổi chéo overlap ở Round 2.
  3. **Slide 3 — Đồng thuận `v0 → v1`:** Bảng số liệu cụ thể đủ 5 chỉ số (`F1`, độ lệch polyline, `kappa`, `ID switch`, `flicker`).
  4. **Slide 4 — 2 Edge Case tiêu biểu & Form CR:** Ảnh minh họa (đã mờ biển số/mặt/GPS), số Form đã gửi & kết quả Coach duyệt (`Approve / Reject / Need info`).
  5. **Slide 5 — Quyết định & 1 Bài học:** Kết quả kiểm mẫu QC 2 (≥ 60 nhãn), Quyết định `Release / Hold / Rework` kèm số liệu + 1 bài học đáng nhớ.
- **Nhật Anh:** Kiểm tra `QCD-26` (100% ảnh trên slide đã làm mờ biển số xe, mặt người nhìn rõ và che GPS) → xuất `present.pdf`.
- **12:19:** **Giơ tay xung phong Present đầu tiên (+4 điểm cộng).**

### 12:20 – 12:50 (30') · Present (4 phút trình bày + 1 phút Hỏi đáp)
- **0:00 – 0:50 · Duy:** Slide 1 (Dữ liệu 10 clip Hà Nội gồm `c09` ban đêm & kết quả Pre-label).
- **0:50 – 1:30 · Hùng:** Slide 2 (Quy trình & đổi vai Round 1 ↔ Round 2).
- **1:30 – 2:25 · Nhật Anh:** Slide 3 (Đồng thuận `v0 → v1` bằng số liệu cụ thể).
- **2:25 – 3:15 · Cường:** Slide 4 (2 edge case đường Hà Nội có ảnh làm mờ + Form CR được duyệt).
- **3:15 – 4:00 · Duy:** Slide 5 (Phiếu QC 2, Quyết định Release/Hold/Rework & 1 bài học).
- **Hỏi đáp (1') + Đặt câu hỏi nhóm khác:** **Cường & Nhật Anh** chuẩn bị 1 câu hỏi dựa trên số liệu thật cho nhóm bạn để lấy trọn **+2đ cộng**.

### 12:50 – 13:00 (10') · Nộp bài, Exit Ticket & Retro
- **Duy + Hùng (3'):** Kiểm tra đủ **8 hạng mục** trong Drive nhóm (không gửi video gốc qua email).
- **4 thành viên (7'):** Làm cá nhân **Exit Ticket 3 câu (7đ)** + **Retro 3 câu (3đ)**.

---

## 5. Cây thư mục nộp đủ 8 hạng mục & Bảng chạy 6 Script lớp + Script CVAT nhóm

### 5.1. Gói nộp trên Drive nhóm *(không gửi file video gốc qua email)*
```text
Drive_Nhom_team01/
├── sources.csv                  # (1) Đủ 12 cột cho c01..c10 (có c09 ban đêm, nguồn & giấy phép hợp lệ)
├── contact_sheet.jpg            # (1) Ảnh ghép kiểm nhanh 10 clip
├── frames/                      # (1) c01..c10, mỗi thư mục đúng 20 ảnh 1280px (team01_cXX_%03d.jpg)
├── guideline_v0.pdf             # (2) Guideline 1 trang v0
├── guideline_v1.pdf             # (2) Guideline v1 sau khi Coach duyệt CR
├── changelog.md                 # (2) Nhật ký thay đổi v0 -> v1 gắn mã CR từng dòng
├── cvat_export/                 # (3) CVAT for video 1.1 (.xml): từng người (R1, R2) + team01_c01_gold.xml, team01_c02_gold.xml + 8 clip riêng
├── iaa_report.md                # (4) Báo cáo đồng thuận v0 & v1 + 3 điểm thấp nhất
├── prelabel_report.md           # (5) Model theo lớp, giữ/sửa/xoá/bỏ sót 10 track đầu, 3 chỗ bỏ sót, 2 dòng lý do
├── edge_cases.csv               # (6) ≥ 5 ca (A–D) có bằng chứng + mã ≥ 3 Form CR đã gửi
├── qc2_sheet.csv                # (7) Mẫu kiểm ≥ 60 nhãn (QC1, QC2, QCV-21..24, QCD-25..27)
├── decision.md                  # (7) Memo quyết định đúng 5 dòng
└── present.pdf                  # (8) 5 Slide chuẩn Task 7 (100% ảnh làm mờ biển số/mặt/GPS)
```

### 5.2. Phân công chạy 6 Script lớp (`K5-L23-Day20-SVM-Student`) & Script hỗ trợ CVAT của nhóm

| Script | Task | Phụ trách | Chức năng |
| :--- | :---: | :--- | :--- |
| `make_clips` *(lớp)* | Task 0 | **Nguyễn Bá Duy** | Đọc `sources.csv`, cắt 10×20 frame 1280 px, đặt tên đúng mẫu, tạo `contact_sheet.jpg` |
| `check_dataset` *(lớp)* | Task 0, 6 | **Nguyễn Bá Duy** | Kiểm đủ 10×20 frame, rộng 1280 px, tên/thứ tự, frame trùng, `sources.csv` (`QCD-25`, `QCD-27`) |
| `prelabel_acceptance` *(lớp)* | Task 2 | **Hoàng Nhật Anh** | So file pre-label với file đã sửa, đếm Giữ / Sửa / Xoá / Bỏ sót theo track |
| `iaa_video` *(lớp)* | Task 4, 6 | **Hoàng Nhật Anh** | Tính F1, độ lệch polyline (px), Cohen's kappa, ID switch, flicker từ XML 1.1 |
| `check_tracks` *(lớp)* | Task 3, 6 | **Cường** (T3) · **Duy** (T6) | Tự kiểm một phần các lỗi `QCV-21..24` trên từng file XML 1.1 |
| `gold_compare` *(lớp)* | Task 6 | **Hoàng Nhật Anh** | So bản của từng người với `team-gold` và gợi ý Release / Hold / Rework |
| `scripts/run_lab20.py` *(nhóm)* | Task 0–6 | **Duy / Nhật Anh** | Đồng bộ 5 nhãn lên CVAT (`--sync-labels`), tạo 12 Job R1 (60f/người) / 4 Job R2 (đổi chéo), tải XML, kiểm QC 2 + IAA + gộp 200 frame |

---

## 6. Chuẩn chất lượng: IAA, Phiếu QC 2 mở rộng, Form CR, Edge Case Registry & Luật Quyết định

### 6.1. Ngưỡng 5 chỉ số Đồng thuận (IAA)
- **F1 theo lớp (`IoU ≥ 0.5`):** Gần 1 là giống nhau; lớp nào thấp → quy tắc lớp đó chưa rõ. *(Lưu ý: `F1 vs team-gold ≥ 0.85` là mốc chấm tối đa 13/13đ phần Chất lượng nhãn — không nhầm với Luật Quyết định Release!)*
- **Độ lệch đường vạch (`lane`):** Trung bình **≤ 5 px** (quy ước Day 11).
- **Cohen's kappa ($\kappa$):** **≥ 0,80** là tốt; **< 0,60** bắt buộc gửi Form CR sửa quy tắc thuộc tính.
- **ID switch:** Hướng về 0; cao là quy tắc nối track khi xe che chưa rõ.
- **Flicker:** Hướng về 0; cao là thuộc tính nhảy bất thường giữa 2 frame liền nhau.
- *Lưu ý so sánh:* Chỉ so `v0 → v1` của chính nhóm mình (không so trực tiếp F1 giữa nhóm cảnh ban đêm/hẻm mờ với nhóm đại lộ ban ngày).

### 6.2. Cấu trúc 10 cột Google Form CR & Edge Case Registry chung
- **Google Form CR của lớp (10 cột):** `cr_id` *(tự sinh `CR-nhóm-số`)* · `team` · `proposer` · `evidence` *(clip + frame + ảnh đã làm mờ biển số/mặt)* · `current_rule` · `problem` *(2 cách hiểu khác nhau là gì)* · `proposed_rule` *(cụ thể, kiểm tra được)* · `impact` *(lớp nào, ước lượng bao nhiêu track bị ảnh hưởng)* · `status` *(Coach điền: Approve / Reject / Need info)* · `coach_note`.
- **Tiêu chí Coach duyệt:** `Approve` (có bằng chứng, quy tắc cụ thể & kiểm tra được) · `Need info` (thiếu bằng chứng / quy tắc cụ thể / ảnh hưởng số track) · `Reject` (thiếu bằng chứng, trái QCVN 41 / Road v2.0, hoặc thực ra là lỗi loại A).
- **Edge Case Registry chung:** Tab chung của cả lớp (**chỉ Coach thêm dòng**, mọi nhóm đọc) gồm: mã ca, mã form gốc, mô tả, quyết định cuối cùng, ví dụ (nhóm + clip + frame), loại cảnh, người duyệt, ngày.

### 6.3. Phiếu QC 2 mở rộng *(dùng kèm `QC1-01..12` Day 11 & `QC2-13..20` Day 20)*

| Mã | Nhóm | Nội dung kiểm tra | Mức |
| :---: | :--- | :--- | :---: |
| `QCV-21` | ID | Một vật giữ một ID suốt clip; không gộp hai vật vào một ID | **Chính** |
| `QCV-22` | Thuộc tính | Không flicker: thuộc tính chỉ đổi khi ngoài thực tế đổi | **Chính** |
| `QCV-23` | Hình vẽ | Đường vạch, vùng không giật > 10 px giữa hai frame liền nhau khi không do xe di chuyển | **Nhẹ** |
| `QCV-24` | Vòng đời track | Track bắt đầu/kết thúc đúng lúc vật vào/ra hình; bị che đánh dấu `occluded` | **Chính** |
| `QCD-25` | Nguồn | Mỗi clip có dòng `sources.csv` với nguồn hợp lệ & giấy phép/đồng ý. Thiếu thông tin → **Hold**; nguồn cấm → **loại clip** | **Nặng** |
| `QCD-26` | Quyền riêng tư | Ảnh đưa ra ngoài thư mục nhóm (slide, Form CR, bảng chung) đã làm mờ biển số, mặt người & che tọa độ GPS | **Chính** |
| `QCD-27` | Quy cách | Đúng 20 frame/clip, rộng 1280 px, tên đúng mẫu (`%03d`), đúng thứ tự, không trùng frame | **Nhẹ** |

### 6.4. Quy tắc Quyết định (Xét nghiêm ngặt theo thứ tự 1 → 5)
1. Mẫu kiểm **< 60 nhãn** → kiểm thêm cho đủ ≥ 60 nhãn.
2. Có **≥ 1 lỗi Nặng** → **Rework** *(riêng `QCD-25` do thiếu thông tin nguồn → **Hold** đến khi bổ sung)*.
3. **Lỗi Chính > 5%** số nhãn đã kiểm → **Rework**.
4. Còn **ca chưa rõ đang chờ Coach duyệt CR** → **Hold**.
5. Còn lại → **Release**.

---

## 7. Rubric 100 điểm + Điểm cộng Present (+10) + Bẫy trừ điểm & Xử lý sự cố

| Tiêu chí | Điểm | Phụ trách | Yêu cầu lấy trọn điểm |
| :--- | :---: | :--- | :--- |
| Thu thập dữ liệu | **10** | Duy + Cường | 10×20f chuẩn 1280 px; đủ 4 loại cảnh (+ `c09` ban đêm); `sources.csv` đủ nguồn & giấy phép hợp lệ; an toàn & quyền riêng tư |
| Guideline v0 → v1 | **10** | Hùng → Nhật Anh | v0 đúng 1 trang (lý do 4–5 lớp + vùng không gán); v1 có `changelog.md` gắn mã CR từng dòng |
| Đo đồng thuận | **12** | Nhật Anh | Đủ 5 chỉ số (`F1`, độ lệch vạch, `kappa`, `ID switch`, `flicker`), số liệu đúng, giải thích được, có đủ v0 & v1 |
| Edge case & Form CR | **13** | Cường + Hùng | ≥ 5 ca có bằng chứng; ≥ 3 Form đúng mẫu 10 cột; **≥ 1 Form được Coach Approve** |
| Kiểm tra & Quyết định | **13** | Duy (R2) | Mẫu ≥ 60 nhãn; đúng mã `QC1/QC2/QCV/QCD`; quyết định khớp 5 bước quy tắc & số liệu; memo đủ 5 dòng |
| Chất lượng nhãn | **22** | Cả nhóm | `F1 vs team-gold` (13đ: ≤ 0,50 → 0đ; ≥ 0,85 → 13đ; ở giữa nội suy tuyến tính) + Lỗi chính mẫu kiểm ≤ 5% (9đ) |
| Slide present | **10** | Hùng + Nhật Anh | Đủ 5 slide đúng cấu trúc Task 7, có số liệu cụ thể, 100% ảnh làm mờ biển số/mặt/GPS |
| Exit ticket + Retro | **10** | 4 cá nhân | 3 câu Exit Ticket (7đ) + 3 câu Retro (3đ) |
| **Điểm cộng Present** | **+10** | Cả nhóm | **Xung phong (+4)** *(bốc thăm +1)* + Trình bày tốt, phân vai rõ (+4) + Hỏi/đáp hay cho nhóm khác (+2) |

**Bẫy trừ điểm tuyệt đối tránh:**
- `−5đ/lỗi` (tối đa `−10đ`) cho mỗi kết luận không có số liệu cụ thể (không dùng *"khoảng"*, *"chắc là"*).
- `−5đ` nếu sửa quy tắc trong nhóm mà không gửi Google Form CR.
- `0/10đ` thu thập nếu có clip quay khi người quay đang lái xe; trần `3/10đ` nếu dùng gói dữ liệu dự phòng của Coach.

### Bảng xử lý sự cố nhanh (Theo Mục 9 `Lab_Day_20.html`)

| Hiện tượng | Cách xử lý chuẩn |
| :--- | :--- |
| Đồng thuận cao bất thường (`F1 > 0.95`) | Kiểm tra có giữ nguyên pre-label hoặc nhìn bài nhau không; mỗi người nêu ≥ 2 chỗ đã sửa pre-label; kiểm lại độ khó của `c01`, `c02`. |
| Kappa thấp nhưng F1 cao | Khung khớp nhau nhưng khác thuộc tính (`lane.style/color`, `traffic_sign.category`, `traffic_light.color`) → gửi Form CR tập trung vào thuộc tính & thêm ảnh ví dụ. |
| Pre-label gần như không dùng được trên cảnh VN | Ghi đúng tỉ lệ xoá và bỏ sót vào `prelabel_report.md` & Slide 1 (đây là bằng chứng có giá trị!); vẽ nhanh bằng Keyframe + Nội suy. |
| Không chạy được model pre-label | Chuyển ngay sang **pre-label dự phòng của lớp** và ghi rõ *"dự phòng"* trong báo cáo. |
| Form CR bị trả `Need info` | Bổ sung ngay `clip + frame` (ảnh mờ biển số), câu quy tắc kiểm tra được và số track bị ảnh hưởng rồi gửi lại. |
| Thiếu thông tin nguồn/giấy phép sau 10:05 | Không đổi clip sau 10:05; ghi rõ `QCD-25` trong `qc2_sheet.csv` và ra quyết định **Hold** đúng luật (không cố ép Release). |

---

## 8. Bộ Template chuẩn (Không điền số liệu giả — Copy & điền kết quả thật)

> **Lưu ý:** Toàn bộ mẫu dưới đây để trống chỗ điền `[...]`. Tuyệt đối không chép số giả vào bài nộp.

### Template 1: `prelabel_report.md` (Task 2)
```markdown
# Báo cáo Pre-label — Nhóm team01
Người thực hiện: Hoàng Nhật Anh | Clip thử nghiệm: `c03` (20 frame — Giao lộ Hà Nội)
- Model theo từng lớp:
  - `lane` / `drivable`: [Tên model hoặc "Pre-label dự phòng lớp"]
  - `traffic_light` / `traffic_sign`: [Tên model hoặc "Pre-label dự phòng lớp"]
- Đánh giá 10 track đầu (`prelabel_acceptance`):
  - Giữ (accept): [...] ([...]%) | Sửa (edit): [...] ([...]%) | Xoá (delete): [...] ([...]%) | Bỏ sót (missed): [...]
  - Số ID switch trước khi sửa: [...]
- 3 chỗ model bỏ sót / sai trên cảnh Việt Nam (đã đưa vào `edge_cases.csv`):
  1. [clip + frame + mô tả thật]
  2. [clip + frame + mô tả thật]
  3. [clip + frame + mô tả thật]
- Chốt dùng cho Round 1 (2 dòng lý do):
  [Dòng 1: dùng pre-label nào cho lớp nào / hoặc vẽ tay keyframe]
  [Dòng 2: căn cứ từ tỉ lệ giữ/sửa/xoá thực tế ở trên]
```

### Template 2: `iaa_report.md` (Task 4 & Task 6)
```markdown
# Báo cáo Đồng thuận (IAA) — v0 → v1 (Nhóm team01)
Overlap clips: `c01` (`giao_lo_co_den`, ngày), `c02` (`hem_vach_mo`, ngày)
Round 1 (v0): `c01` (Duy vs Nhật Anh) · `c02` (Cường vs Hùng)
Round 2 (v1 — đổi chéo): `c01` (Cường vs Hùng) · `c02` (Duy vs Nhật Anh)

| Chỉ số | v0 | v1 | Δ | Ngưỡng tham chiếu |
| :--- | :---: | :---: | :---: | :---: |
| F1 tổng (`IoU ≥ 0.5`) | [...] | [...] | [...] | Gần 1 (chấm điểm team-gold ≥ 0.85) |
| Độ lệch đường vạch (`lane`, px) | [...] | [...] | [...] | ≤ 5 px (quy ước Day 11) |
| Cohen's kappa (thuộc tính) | [...] | [...] | [...] | ≥ 0.80 tốt; < 0.60 gửi Form CR |
| ID switch | [...] | [...] | [...] | → 0 |
| Flicker | [...] | [...] | [...] | = 0 |

## 3 chỗ đồng thuận thấp nhất ở v0
1. [Lớp/thuộc tính + chỉ số thật] — Loại [A/B/C/D] → [Mã CR hoặc cách xử lý]
2. [Lớp/thuộc tính + chỉ số thật] — Loại [A/B/C/D] → [Mã CR hoặc cách xử lý]
3. [Lớp/thuộc tính + chỉ số thật] — Loại [A/B/C/D] → [Mã CR hoặc cách xử lý]
```

### Template 3: `edge_cases.csv` & `changelog.md` (Task 5 & Task 6)
```csv
case_id,clip_id,frames,description,ann1_action,ann2_action,category,cr_id,resolution
EC-01,[cXX],[fXX-fYY],[Mo ta ca kho that khi gan thu / do IAA],[Cach gan nguoi 1],[Cach gan nguoi 2],[A/B/C/D],[CR-team01-01],[Quyet dinh sau khi Coach duyet]
```

```markdown
# Changelog Guideline — Nhóm team01
## v1 (04/12/2026)
- **[CR-team01-01 | Status: ...]:** [Nội dung quy tắc đã sửa cụ thể] *(Ảnh hưởng: [...] track ở [...])*.
- **[CR-team01-02 | Status: ...]:** [Nội dung quy tắc đã sửa cụ thể] *(Ảnh hưởng: [...] track ở [...])*.
## v0 (04/12/2026)
- Khởi tạo guideline 1 trang cho 5 lớp chính (`cvat_labels_road_v0.json`), 5 quy tắc video và vùng không gán (gồm logo góc dưới phải ở clip ban đêm `c09`).
```

### Template 4: `decision.md` *(Đúng 5 dòng chuẩn Mục 7 `Lab_Day_20.html`)*
```text
Nhóm: team01   Guideline: v1   Ngày: 04/12/2026   Dữ liệu: [10] clip / [200] frame ([...] tự quay, [...] dashcam, [...] Creative Commons)
Mẫu kiểm: [...] nhãn (≥ 60) · lỗi nặng: [...] · lỗi chính: [...]% · lỗi nhẹ: [...] · lỗi dữ liệu (QCD): [...]
Đồng thuận (2 overlap clip): F1 [...] → [...], kappa [...] → [...], ID switch [...] → [...]
Quyết định: [Release / Hold / Rework] — lý do: [khớp đúng thứ tự 5 bước quy tắc quyết định & số liệu thật]
Rủi ro còn lại: [nêu rõ rủi ro thực tế trên dữ liệu, ví dụ ánh sáng đêm c09 hoặc nguồn đang chờ bổ sung]
```

---

## 9. Ôn tập nhanh Exit Ticket (7đ) & Retro (3đ)

1. **Tính nhanh F1 (`IoU ≥ 0.5`):** Người A có $N_A$ nhãn, người B có $N_B$ nhãn, khớp $M$ cặp:
   $$\text{Precision} = \frac{M}{N_A}, \quad \text{Recall} = \frac{M}{N_B}, \quad F_1 = \frac{2M}{N_A + N_B}$$
2. **Đếm Flicker:** Đèn chuyển màu thật (`G, G, Y, Y, R, R`) → **0 flicker**. Nhảy qua lại bất thường giữa 2 frame liền nhau (`R, R, G, R, R`) → đếm các lần chuyển sai (`R→G`, `G→R`).
3. **Chọn nguồn hợp lệ:** Tự quay (không phải người lái, kẹp cố định, quay ngang) · Dashcam người thân có đồng ý dùng nội bộ · YouTube **Creative Commons (CC BY)**. Loại ngay Standard YouTube License, TikTok/Facebook re-up, tai nạn, vừa lái vừa quay, dataset chưa đọc điều khoản (WoodScape, BDD100K…).
4. **Retro (3 câu — 3đ):** Trả lời ngắn gọn kèm **số liệu thật của nhóm**: (1) Chỉ số nào bất ngờ nhất, vì sao? (2) Quy tắc nào thay đổi mạnh nhất từ v0 sang v1? (3) Nếu thu thập lại dữ liệu, nhóm sẽ đổi gì về nguồn, loại cảnh, cách chọn overlap clip?
