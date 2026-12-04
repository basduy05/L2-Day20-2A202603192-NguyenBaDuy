# Kế Hoạch Thực Chiến & Phân Công 4 Thành Viên — Lab Ngày 20: Xưởng Nhãn Video Road/SVM

> **Khóa học:** AI20K K5 · L2–L3 · Ngày 20 · **Thời lượng:** 09:30 – 13:00 (210 phút)  
> **Thành viên nhóm (4 người):** Nguyễn Bá Duy · Hoàng Nhật Anh · Nguyễn Đức Cường · Phạm Mạnh Hùng  
> **Nguồn dữ liệu chính:** `https://www.youtube.com/watch?v=Pm75pYEMQEs` — *"POV Driving in Hanoi – Ring Road 2.5 in 4K | Smooth City Drive"* (Kênh **Raw Hanoi Sounds** / `@Rawhanoisounds`, Hà Nội — 100% giao thông Việt Nam)  
> **Quy mô dữ liệu:** 10 clip × 20 frame (4 giây @ 5 fps, rộng 1280 px) = **200 frame**

---

> [!WARNING]
> **HAI LƯU Ý SỐNG CÒN CẦN KIỂM TRA TRƯỚC MỐC COACH KIỂM 10:05 (`QCD-25`)**
> 1. **Giấy phép YouTube (`Creative Commons` vs `Standard YouTube License`):** Đề bài chỉ cho phép video YouTube ghi rõ giấy phép **Creative Commons (CC BY)** ở cuối phần Mô tả video; video giấy phép chuẩn (*Standard YouTube License*) bị xếp vào nguồn không hợp lệ (`QCD-25` — lỗi nặng). Hãy kiểm tra mục **License** dưới phần mô tả của `Pm75pYEMQEs` ngay bây giờ!
> 2. **Quy định "10 video khác nhau, mỗi video chỉ lấy 1 đoạn":** Đề bài ghi *"10 video khác nhau, mỗi video chỉ lấy 1 đoạn"*. Nếu nhóm cắt cả 10 clip từ **1 file video dài `Pm75pYEMQEs`**, hãy **hỏi xác nhận nhanh với Coach ở Kickoff (09:30–09:40)** xem có được chấp nhận cắt 10 đoạn rời rạc (mỗi đoạn thuộc một tuyến/ngã tư khác nhau trên Vành đai 2.5) hay không.
>    - **Nếu Coach đồng ý:** Dùng nguyên kịch bản chia 4 khúc video dưới đây — nhóm sẽ xong Task 0 cực nhanh (< 15 phút)!
>    - **Nếu Coach yêu cầu 10 link khác nhau:** Giữ 1–2 đoạn đẹp nhất từ `Pm75pYEMQEs` và tải thêm các video đường Hà Nội khác trên kênh `@Rawhanoisounds` hoặc video tự quay/CC BY VN khác, cấu trúc phân vai bên dưới **vẫn giữ nguyên 100%**.

---

## Mục lục

1. [Phân vai nhóm 4 người & Cơ chế đổi vai (Round 1 ↔ Round 2)](#1-phân-vai-nhóm-4-người--cơ-chế-đổi-vai-round-1--round-2)
2. [Chiến lược chia 4 khúc video `Pm75pYEMQEs` để cắt đủ 10 Clip (200 Frame)](#2-chiến-lược-chia-4-khúc-video-pm75pyemqes-để-cắt-đủ-10-clip-200-frame)
3. [Script cắt tự động 10 Clip × 20 Frame + Contact Sheet trong 1 phút](#3-script-cắt-tự-động-10-clip--20-frame--contact-sheet-trong-1-phút)
4. [Kịch bản thực chiến theo từng khung giờ (09:30 – 13:00)](#4-kịch-bản-thực-chiến-theo-từng-khung-giờ-0930--1300)
5. [Cây thư mục nộp đủ 8 hạng mục & Bảng chạy 6 Script lớp](#5-cây-thư-mục-nộp-đủ-8-hạng-mục--bảng-chạy-6-script-lớp)
6. [Chuẩn chất lượng: IAA, Phiếu QC 2 & Luật Quyết định](#6-chuẩn-chất-lượng-iaa-phiếu-qc-2--luật-quyết-định)
7. [Rubric 100 điểm + Chiến thuật săn +10 điểm cộng & Né bẫy trừ điểm](#7-rubric-100-điểm--chiến-thuật-săn-10-điểm-cộng--né-bẫy-trừ-điểm)
8. [Bộ Template điền sẵn cho `Pm75pYEMQEs` (Copy–Paste)](#8-bộ-template-điền-sẵn-cho-pm75pyemqes-copypaste)
9. [Ôn tập nhanh Exit Ticket (7đ) & Retro (3đ)](#9-ôn-tập-nhanh-exit-ticket-7đ--retro-3đ)

---

## 1. Phân vai nhóm 4 người & Cơ chế đổi vai (Round 1 ↔ Round 2)

Theo đúng yêu cầu của đề bài cho **nhóm 4 người**: `2 Annotator` (1 người kiêm `Data Lead`), `1 Reviewer`, `1 Guideline Owner`, và **đổi vai ở Round 2 (Task 6)**.

```mermaid
flowchart LR
    subgraph R1["Round 1 (09:30 – 11:50)"]
        D1["Nguyễn Bá Duy\nData Lead + Annotator 1\n(100 frame)"]
        A1["Hoàng Nhật Anh\nPre-label Lead + Annotator 2\n(100 frame)"]
        C1["Nguyễn Đức Cường\nReviewer\n(20 frame + Review)"]
        H1["Phạm Mạnh Hùng\nGuideline Owner\n(20 frame + CR/Drive)"]
    end

    subgraph R2["Round 2 — Đổi vai (11:50 – 12:20)"]
        D2["Nguyễn Bá Duy\nReviewer R2\n(Gold + QC 2 + Memo)"]
        A2["Hoàng Nhật Anh\nGuideline Owner R2\n(v1 + Changelog + IAA v1)"]
        C2["Nguyễn Đức Cường\nAnnotator 1 R2\n(Sửa c01, c02 theo v1)"]
        H2["Phạm Mạnh Hùng\nAnnotator 2 R2\n(Sửa c01, c02 theo v1)"]
    end

    D1 --> D2
    A1 --> A2
    C1 --> C2
    H1 --> H2
```

### Bảng phân công chi tiết cho từng thành viên

| Thành viên | Vai Round 1 (09:30 – 11:50) | Vai Round 2 (11:50 – 12:20) | Đầu việc cụ thể & Sản phẩm phụ trách |
| :--- | :--- | :--- | :--- |
| **Nguyễn Bá Duy** | **Data Lead + Annotator 1** *(Cắt clip, CVAT & Gán 100f)* | **Reviewer (Round 2)** *(Team-Gold, QC 2 & Memo)* | • **Task 0:** Quét **1/4 đầu video** chọn 3 mốc (`c01`, `c03`, `c04`); gom đủ 10 mốc `start_time` chạy script `ffmpeg`/`make_clips` cắt 200 frame + `contact_sheet.jpg` + `check_dataset`; tạo task CVAT; trả lời Coach lúc 10:05.<br>• **Task 3 (R1):** Gán độc lập `c01`, `c02` (overlap) + `c03`, `c04`, `c05` (riêng) = **100 frame**.<br>• **Task 6 (R2):** So 2 bản Round 2 của Cường & Hùng để chốt **`team-gold`**; lấy mẫu **≥ 60 nhãn** clip riêng chấm `qc2_sheet.csv`; kiểm `QCD-25..27`; viết `decision.md` (5 dòng).<br>• **Present:** Nói Slide 1 (50s) & Slide 5 (45s). |
| **Hoàng Nhật Anh** | **Annotator 2 + Pre-label Lead** *(Model Pre-label, IAA & Gán 100f)* | **Guideline Owner & Metrics (Round 2)** | • **Task 0:** Quét **1/4 thứ hai video** chọn 2 mốc (`c02` khó nhất làm Overlap 2 + `c06`); hỗ trợ tạo task CVAT.<br>• **Task 2:** Chạy model pre-label (hoặc gói dự phòng lớp) trên `c03`, chạy `prelabel_acceptance`, viết `prelabel_report.md` + 3 lỗi bỏ sót trên đường Hà Nội.<br>• **Task 3 (R1):** Gán độc lập `c01`, `c02` (overlap) + `c06`, `c07`, `c08` (riêng) = **100 frame**.<br>• **Task 4 & 6:** Chạy `iaa_video` (v0 & v1) và `gold_compare`, điền tab "Bảng đồng thuận" lớp, viết `iaa_report.md`.<br>• **Task 6 (R2):** Hoàn thiện `guideline_v1.pdf` + `changelog.md` gắn đủ mã CR, kiểm làm mờ biển số/mặt/GPS (`QCD-26`) trước khi nộp.<br>• **Present:** Nói Slide 3 (55s). |
| **Nguyễn Đức Cường** | **Reviewer (Round 1)** *(Duyệt cảnh, Review chéo & Phân loại A–D)* | **Annotator 1 (Round 2)** *(Gán lại `c01`, `c02` theo v1)* | • **Task 0:** Quét **1/4 thứ ba video** chọn 3 mốc (`c07`, `c08` nhiều biển báo + `c09` đoạn bóng râm/gầm cầu/ánh sáng khó); kiểm 10 mốc cách xa nhau, không trùng cảnh, không mờ/chói trên `contact_sheet.jpg`.<br>• **Task 1:** Gán thử 1/3 frame mẫu, soi lỗ hổng diễn giải của Guideline v0.<br>• **Task 3 (R1):** Gán 1 clip riêng `c09` (**20 frame**), sau đó kiểm chéo clip riêng của Duy, Nhật Anh, Hùng + chạy `check_tracks` bắt sớm `QCV-21..24`.<br>• **Task 5:** Dẫn dắt phân loại bất đồng A–D; chụp & **làm mờ biển số xe, mặt người, GPS** ảnh bằng chứng.<br>• **Task 6 (R2):** Sửa độc lập các track bị ảnh hưởng theo Guideline v1 trên `c01`, `c02` (không trao đổi với Hùng).<br>• **Present:** Nói Slide 4 (50s). |
| **Phạm Mạnh Hùng** | **Guideline Owner (Round 1)** *(Guideline v0, `sources.csv`, CR Form & Slide)* | **Annotator 2 (Round 2)** *(Gán lại `c01`, `c02` theo v1)* | • **Task 0:** Quét **1/4 cuối video** chọn 2 mốc (`c05` vạch rõ + `c10` tổng hợp); lập thư mục Drive nhóm & điền đủ 10 dòng `sources.csv`.<br>• **Task 1:** Viết `guideline_v0.pdf` đúng **1 trang** (5 lớp chính, 5 quy tắc video, vùng không gán, ca chưa rõ), gán thử 1/3 frame.<br>• **Task 3 (R1):** Gán 1 clip riêng `c10` (**20 frame**), chuẩn hóa tên toàn bộ file trong `cvat_export/`.<br>• **Task 5:** Hoàn thiện `edge_cases.csv` (≥ 5 ca), gửi **≥ 3 Google Form CR** lên lớp, theo dõi Coach duyệt.<br>• **Task 6 (R2):** Sửa độc lập các track bị ảnh hưởng theo Guideline v1 trên `c01`, `c02` (không trao đổi với Cường).<br>• **Task 7 & Present:** Biên tập hoàn thiện `present.pdf` (5 slide), nói Slide 2 (40s). |

---

## 2. Chiến lược chia 4 khúc video `Pm75pYEMQEs` để cắt đủ 10 Clip (200 Frame)

Thay vì 1 người ngồi xem hết cả video dài rất mất thời gian, **cả 4 người mở cùng file video đã tải (hoặc xem trực tiếp trên YouTube)**, mỗi người quét **1/4 thời lượng video** trong đúng **5 phút đầu Task 0** để nhặt ra **10 đoạn 4 giây cách xa nhau (tối thiểu cách nhau 30–60 giây)**, đảm bảo phủ trọn 4 loại cảnh bắt buộc trên tuyến Vành đai 2.5 (Tây Hồ – Cầu Giấy – Hoàng Mai, Hà Nội):

| Clip ID | Vai trò | Loại cảnh bắt buộc | Kịch bản cần nhặt trong `Pm75pYEMQEs` | Người quét tìm `start_time` | Người gán Round 1 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **`c01`** | **Overlap 1** *(Khó nhất)* | Giao lộ có đèn (`giao_lo_co_den`) | Ngã tư lớn có đèn tín hiệu đổi màu hoặc có mũi tên/đếm ngược + đông xe máy chờ đèn | **Nguyễn Bá Duy** *(Khúc 1/4 đầu)* | **Duy** + **Nhật Anh** *(độc lập)* |
| **`c02`** | **Overlap 2** *(Khó nhất)* | Hẻm / vạch mờ (`hem_vach_mo`) | Đoạn đường hẹp / nút thắt Vành đai 2.5 vạch mờ hoặc không vạch, xe máy cắt ngang che mặt đường liên tục | **Hoàng Nhật Anh** *(Khúc 2/4)* | **Duy** + **Nhật Anh** *(độc lập)* |
| **`c03`** | Clip riêng 1 | Giao lộ có đèn (`giao_lo_co_den`) | Ngã tư có đèn + vạch dừng + vạch qua đường *(dùng làm clip test **Task 2 Pre-label**)* | **Nguyễn Bá Duy** *(Khúc 1/4 đầu)* | **Nguyễn Bá Duy** |
| **`c04`** | Clip riêng 2 | Đường vạch rõ (`vach_ro`) | Đoạn đại lộ mở rộng thẳng, vạch phân làn trắng đứt/liền rõ nét | **Nguyễn Bá Duy** *(Khúc 1/4 đầu)* | **Nguyễn Bá Duy** |
| **`c05`** | Clip riêng 3 | Đường vạch rõ (`vach_ro`) | Đoạn có vạch tim đường màu vàng hoặc vạch liền/mũi tên rõ nét | **Phạm Mạnh Hùng** *(Khúc 4/4 cuối)* | **Nguyễn Bá Duy** |
| **`c06`** | Clip riêng 4 | Hẻm / vạch mờ (`hem_vach_mo`) | Đoạn đường cũ / khu dân cư ven Vành đai 2.5 mờ vạch hoặc không kẻ làn | **Hoàng Nhật Anh** *(Khúc 2/4)* | **Hoàng Nhật Anh** |
| **`c07`** | Clip riêng 5 | Nhiều biển báo (`nhieu_bien`) | Cụm ≥ 3 biển báo QCVN 41 (cấm đỗ, cấm rẽ, chỉ dẫn làn đường) | **Nguyễn Đức Cường** *(Khúc 3/4)* | **Hoàng Nhật Anh** |
| **`c08`** | Clip riêng 6 | Nhiều biển báo (`nhieu_bien`) | Đoạn gần cầu vượt / nút giao có biển chỉ dẫn lớn + biển phụ chữ tiếng Việt | **Nguyễn Đức Cường** *(Khúc 3/4)* | **Hoàng Nhật Anh** |
| **`c09`** | Clip riêng 7 | Điều kiện khó *(Ánh sáng/bóng râm)* | Đoạn gầm cầu vượt / ngược nắng / bóng râm gắt hoặc khu vực đang thi công rào chắn | **Nguyễn Đức Cường** *(Khúc 3/4)* | **Nguyễn Đức Cường** |
| **`c10`** | Clip riêng 8 | Tổng hợp (`vach_ro` / giao lộ) | Đoạn đường nội đô Hà Nội nhìn rõ mặt đường, kết hợp vạch + biển báo | **Phạm Mạnh Hùng** *(Khúc 4/4 cuối)* | **Phạm Mạnh Hùng** |

> **Tổng tải kiểm tra khớp 100% đề bài cho nhóm 4 người:**
> - **Duy:** `c01`, `c02` (overlap) + `c03`, `c04`, `c05` (riêng) = **5 clip = 100 frame**.
> - **Nhật Anh:** `c01`, `c02` (overlap) + `c06`, `c07`, `c08` (riêng) = **5 clip = 100 frame**.
> - **Cường:** `c09` (riêng) = **1 clip = 20 frame** + kiểm chéo clip riêng.
> - **Hùng:** `c10` (riêng) = **1 clip = 20 frame** + Guideline/Drive/CR.
> - **Tổng dataset:** **10 clip × 20 frame = 200 frame**.

---

## 3. Script cắt tự động 10 Clip × 20 Frame + Contact Sheet trong 1 phút

Sau khi tải xong video `Pm75pYEMQEs` về đặt tại `raw/v_hanoi_25.mp4` và cả 4 người gửi đủ 10 mốc `start_time`, **Nguyễn Bá Duy** chỉ cần thay đúng 10 mốc giờ dưới đây rồi chạy 1 lệnh PowerShell để xuất sạch 200 frame đúng quy chuẩn (`1280px`, `5fps`, `%03d.jpg`, không lỗi thứ tự):

```powershell
# Thay TEAM thành mã nhóm thực tế (VD: team04) và thay 10 mốc start_time (hh:mm:ss) nhóm đã chọn
$TEAM = "teamX"
$VIDEO = "raw/v_hanoi_25.mp4"

$clips = @(
    @{ id = "c01"; ss = "00:01:10" }, # Overlap 1 - Giao lộ có đèn
    @{ id = "c02"; ss = "00:05:20" }, # Overlap 2 - Hẻm / vạch mờ / xe máy che
    @{ id = "c03"; ss = "00:02:35" }, # Clip riêng 1 - Giao lộ (test Pre-label)
    @{ id = "c04"; ss = "00:03:45" }, # Clip riêng 2 - Vạch rõ 1
    @{ id = "c05"; ss = "00:14:10" }, # Clip riêng 3 - Vạch rõ 2
    @{ id = "c06"; ss = "00:07:05" }, # Clip riêng 4 - Hẻm / vạch mờ 2
    @{ id = "c07"; ss = "00:09:15" }, # Clip riêng 5 - Nhiều biển báo 1
    @{ id = "c08"; ss = "00:11:30" }, # Clip riêng 6 - Nhiều biển báo 2
    @{ id = "c09"; ss = "00:12:50" }, # Clip riêng 7 - Gầm cầu / ánh sáng khó
    @{ id = "c10"; ss = "00:16:00" }  # Clip riêng 8 - Tổng hợp
)

foreach ($c in $clips) {
    $outDir = "frames/$($c.id)"
    New-Item -ItemType Directory -Force -Path $outDir | Out-Null
    ffmpeg -y -ss $c.ss -i $VIDEO -vf "fps=5,scale=1280:-2" -frames:v 20 -q:v 2 "$outDir/${TEAM}_$($c.id)_%03d.jpg"
    $count = (Get-ChildItem "$outDir/*.jpg").Count
    Write-Host "$($c.id): $count frames"
}
```

**Lưu ý kỹ thuật khi cắt từ video 4K:**
- Đặt `-ss` **trước** `-i $VIDEO` giúp `ffmpeg` tua cực nhanh (chỉ mất ~1–2 giây/clip ngay cả với video 4K).
- Bắt buộc kiểm kết quả in ra màn hình: cả 10 clip đều phải hiện **`20 frames`** (tổng 200 ảnh).
- Tạo `contact_sheet.jpg` bằng script `make_clips` của repo `K5-L23-Day20-SVM-Student` (hoặc `ffmpeg`), rồi chạy ngay `check_dataset` trước 10:05.

---

## 4. Kịch bản thực chiến theo từng khung giờ (09:30 – 13:00)

### 09:30 – 09:40 (10') · Kickoff
- **Duy:** Xác nhận ngay với Coach về nguồn `Pm75pYEMQEs` (kiểm giấy phép + việc cắt 10 đoạn rời rạc trên tuyến Vành đai 2.5).
- **Cả nhóm:** Chốt vai trò (Mục 1), mở sẵn CVAT, Google Drive nhóm, Google Sheet & Google Form lớp.

### 09:40 – 10:05 (25') · Task 0 — Chọn 10 đoạn, Cắt 200 Frame & Tạo Task CVAT `[GATE 10:05]`
- **09:40 – 09:46 (6'):** Cả 4 người quét song song 4 khúc video (Mục 2) → ném 10 mốc `start_time` + mô tả cảnh vào Google Sheet của **Hùng**.
- **09:46 – 09:53 (7'):** **Duy** chạy script PowerShell ở Mục 3 cắt trọn 10 clip × 20 frame + xuất `contact_sheet.jpg`. **Cường** mở `contact_sheet.jpg` soi nhanh chất lượng (nếu đoạn nào mờ, rung hoặc ít phần tử đường → báo Duy dịch `start_time` +10s cắt lại ngay trong 30 giây).
- **09:53 – 10:00 (7'):**
  - **Hùng:** Hoàn thiện đủ 10 dòng `sources.csv`, upload `frames/`, `sources.csv`, `contact_sheet.jpg` lên Drive nhóm.
  - **Duy + Nhật Anh:** Chạy `check_dataset` (pass `QCD-25`, `QCD-27`) và tạo 12 task trên CVAT:
    - Overlap `c01`, `c02`: tạo 4 task riêng (`teamX_c01_duy`, `teamX_c01_nhatanh`, `teamX_c02_duy`, `teamX_c02_nhatanh`).
    - Clip riêng `c03`–`c10`: tạo 8 task (`teamX_c03_duy` … `teamX_c10_hung`).
- **10:00 – 10:05 (5'):** Kiểm chéo toàn bộ CVAT task (đủ 20 ảnh/task, đúng thứ tự `001..020`). **Duy** sẵn sàng trình bày với Coach lúc **10:05**.

### 10:05 – 10:20 (15') · Task 1 — Guideline v0 (1 trang) & Gán thử 3 Frame
- **10:05 – 10:10 (5'):** Cả nhóm nhìn `contact_sheet.jpg`, chốt **5 lớp chính** (`lane`, `drivable`, `traffic_light`, `traffic_sign`, `stop_line` hoặc `crosswalk`) và ghi rõ lý do bằng số liệu đếm trên 10 clip Hà Nội.
- **10:10 – 10:15 (5'):** **Hùng** hoàn thiện `guideline_v0.pdf` đúng 1 trang (từ Template 2 Mục 8) — chú ý ghi rõ **vùng không gán** (nắp capo / góc kính phản chiếu / watermark nếu có).
- **10:15 – 10:20 (5'):** **Duy, Nhật Anh, Cường** mỗi người gán thử 1 frame khó trên CVAT theo v0 → báo ngay chỗ phân vân cho **Hùng** nhập ≥ 3 dòng đầu tiên vào `edge_cases.csv`.

### 10:20 – 10:35 (15') · Task 2 — Chạy & Đánh giá Pre-label trên `c03`
- **10:20 – 10:27 (7'):** **Nhật Anh** chạy model pre-label (YOLOv8 COCO / YOLOP / SegFormer; nếu lỗi quá 3' thì dùng ngay gói dự phòng của lớp và ghi rõ *"dự phòng"*) trên `c03` (20 frame) rồi import vào CVAT.
- **10:27 – 10:33 (6'):** **Nhật Anh + Duy + Cường** rà 10 track đầu tiên, chạy `prelabel_acceptance` đếm: **Giữ / Sửa / Xoá / Bỏ sót** + **ID switch trước khi sửa**.
- **10:33 – 10:35 (2'):** **Nhật Anh** hoàn tất `prelabel_report.md`; **Hùng** đưa **3 lỗi bỏ sót của model trên đường Hà Nội** vào `edge_cases.csv`.

### 10:35 – 11:05 (30') · Task 3 — Round 1: Gán nhãn độc lập
> **Cấm trao đổi:** Khi gán `c01`, `c02`, **Duy** và **Nhật Anh** tuyệt đối không nhìn màn hình hay bàn quy tắc với nhau! Dùng **Track mode + Keyframe (001, 005, 010, 015, 020) + Nội suy** để giữ tốc độ ~4–5 phút/clip. Mỗi người ghi nhớ ít nhất **2 chỗ đã sửa pre-label**.

- **Nguyễn Bá Duy:** `c01`, `c02` (10:35–10:47) → `c03`, `c04`, `c05` (10:47–11:03) → Export **CVAT for video 1.1** (`teamX_c01_duy.xml`…).
- **Hoàng Nhật Anh:** `c01`, `c02` (10:35–10:47) → `c06`, `c07`, `c08` (10:47–11:03) → Export XML 1.1 (`teamX_c01_nhatanh.xml`…).
- **Nguyễn Đức Cường (Reviewer R1):** `c09` (10:35–10:43) → Kiểm chéo các clip riêng khi xong + chạy `check_tracks` ghi lỗi mã QC (10:43–11:05).
- **Phạm Mạnh Hùng (Guideline Owner R1):** `c10` (10:35–10:43) → Rà tên file trong `cvat_export/`, dựng khung Slide 1–2 và chuẩn bị Form CR nháp (10:43–11:05).
- *Plan B nếu trễ > 5 phút:* Cắt bớt 1–2 clip riêng cuối, **không bao giờ cắt 2 overlap clip (`c01`, `c02`)**.

### 11:05 – 11:20 (15') · Task 4 — Đo đồng thuận (IAA v0)
- **11:05 – 11:12 (7'):** **Nhật Anh** (Duy hỗ trợ) chạy `iaa_video` trên `c01`, `c02` (Duy vs Nhật Anh) → ra đủ 5 chỉ số: **F1 theo lớp, Độ lệch polyline (px), Cohen's kappa, ID switch, Flicker**.
- **11:12 – 11:20 (8'):** **Nhật Anh** điền dòng v0 vào tab **"Bảng đồng thuận"** Sheet lớp + `iaa_report.md`. **Cường + Hùng** chốt **3 điểm đồng thuận thấp nhất** chuyển sang Task 5.

### 11:20 – 11:30 (10') · Nghỉ giữa buổi

### 11:30 – 11:50 (20') · Task 5 — Phân loại bất đồng, Edge-case Log & Form CR
- **11:30 – 11:38 (8'):** **Cường** dẫn cả nhóm mở song song 2 bản của Duy & Nhật Anh tại 3 điểm yếu nhất, phân đúng 4 loại:
  - **(A) Một người gán sai** → sửa nội bộ, không làm CR.
  - **(B) Quy tắc chưa rõ, hiểu 2 cách** → gửi Form CR.
  - **(C) Quá mờ/khó, không gán cũng đúng** → gửi Form CR định ngưỡng.
  - **(D) Lỗi dữ liệu** (chói nắng, rung, kính mờ, frame trùng) → **Duy** ghi cột `note` trong `sources.csv` + thêm vùng không gán (**không đổi clip**).
- **11:38 – 11:44 (6'):**
  - **Cường:** Chụp ảnh frame bằng chứng và **làm mờ biển số xe Hà Nội, mặt người đi đường, che GPS** (`QCD-26`).
  - **Hùng:** Chốt `edge_cases.csv` (≥ 5 ca) và gửi **≥ 3 Google Form CR** (loại B/C), đủ 5 ý: bằng chứng mờ biển số, quy tắc cũ, 2 cách hiểu, quy tắc mới có ngưỡng đo (px/frame/%), số track bị ảnh hưởng.
- **11:44 – 11:50 (6'):** **Hùng + Nhật Anh** theo dõi Coach duyệt; bổ sung ngay trong 1' nếu dính `Need info` để chắc chắn đạt **≥ 1–3 Form `Approve`**.

### 11:50 – 12:10 (20') · Task 6 — ĐỔI VAI, Round 2, Phiếu QC 2 & Quyết định
> **ĐỔI VAI:** `Cường` → Annotator 1 · `Hùng` → Annotator 2 · `Duy` → Reviewer · `Nhật Anh` → Guideline Owner & Metrics

- **11:50 – 11:58 (8'):**
  - **Cường & Hùng (Annotator R2):** Sửa **độc lập** các track bị ảnh hưởng bởi v1 trên `c01`, `c02` → xuất `teamX_c01_cuong_r2.xml`, `teamX_c01_hung_r2.xml`, `teamX_c02_cuong_r2.xml`, `teamX_c02_hung_r2.xml`.
  - **Duy (Reviewer R2):** Chấm mẫu **≥ 60 nhãn** trên các clip riêng (`c06`–`c10` ưu tiên, bổ sung `c03`–`c05`) vào `qc2_sheet.csv`; chạy `check_dataset` kiểm `QCD-25..27`.
  - **Nhật Anh (Guideline Owner R2):** Hoàn thiện `guideline_v1.pdf` + `changelog.md` gắn đúng mã CR từng dòng.
- **11:58 – 12:06 (8'):**
  - **Duy:** So bản Round 2 của Cường & Hùng chốt **`teamX_c01_gold.xml`** và **`teamX_c02_gold.xml`**; chạy `check_tracks` đảm bảo sạch lỗi.
  - **Nhật Anh:** Chạy `iaa_video` v1 → điền bảng **v0 → v1** vào Sheet lớp & `iaa_report.md`; chạy `gold_compare` kiểm tra F1 vs team-gold (**≥ 0.85**).
- **12:06 – 12:10 (4'):** **Duy + Nhật Anh** áp 5 bước luật quyết định → **Duy** hoàn tất `decision.md` (5 dòng).

### 12:10 – 12:20 (10') · Task 7 — Hoàn thiện 5 Slide Present
- **Hùng:** Ráp số liệu thực vào 5 slide (mỗi slide chỉ 3–4 gạch đầu dòng + 1 bảng/ảnh nhỏ).
- **Nhật Anh:** Kiểm tra `QCD-26` (100% ảnh trên slide đã làm mờ biển số xe + mặt người + GPS) → xuất `present.pdf`.
- **12:19:** **Giơ tay xung phong Present đầu tiên (+4 điểm cộng).**

### 12:20 – 12:50 (30') · Present (4 phút trình bày + 1 phút Hỏi đáp)
- **0:00 – 0:50 · Duy:** Slide 1 (Dữ liệu 10 clip Vành đai 2.5 Hà Nội, nguồn, 4 loại cảnh, clip loại).
- **0:50 – 1:30 · Hùng:** Slide 2 (Quy trình & đổi vai Round 1 ↔ Round 2 cho 4 người).
- **1:30 – 2:25 · Nhật Anh:** Slide 3 (Pre-label trên đường Hà Nội + Số liệu IAA v0 → v1).
- **2:25 – 3:15 · Cường:** Slide 4 (2 Edge cases đường Hà Nội có ảnh mờ + Form CR được duyệt).
- **3:15 – 4:00 · Duy:** Slide 5 (Phiếu QC 2 ≥ 60 nhãn, Quyết định Release/Hold/Rework & 1 bài học).
- **Cường & Nhật Anh:** Đặt 1 câu hỏi sắc bén dựa trên số liệu cho nhóm khác để lấy trọn **+2đ cộng**.

### 12:50 – 13:00 (10') · Nộp bài, Exit Ticket & Retro
- **Duy + Hùng (3'):** Kiểm đủ **8 hạng mục** trên Drive nhóm.
- **4 thành viên (7'):** Làm cá nhân **Exit Ticket (7đ)** + **Retro (3đ)**.

---

## 5. Cây thư mục nộp đủ 8 hạng mục & Bảng chạy 6 Script lớp

### 5.1. Gói nộp trên Drive nhóm *(không gửi file video gốc qua email)*
```text
Drive_Nhom_teamX/
├── sources.csv                  # (1) 10 dòng cho c01..c10 (URL Pm75pYEMQEs, giấy phép, start_time, note)
├── contact_sheet.jpg            # (1) Ảnh ghép kiểm nhanh 10 clip
├── frames/                      # (1) 10 thư mục c01..c10, mỗi thư mục đúng 20 ảnh 1280px (%03d.jpg)
├── guideline_v0.pdf             # (2) Guideline 1 trang v0
├── guideline_v1.pdf             # (2) Guideline v1 sau khi Coach duyệt CR
├── changelog.md                 # (2) Nhật ký thay đổi v0 -> v1 gắn mã CR
├── cvat_export/                 # (3) CVAT for video 1.1 (.xml): R1, R2, gold (c01, c02) + 8 clip riêng
├── iaa_report.md                # (4) Đồng thuận v0 & v1 + 3 điểm thấp nhất
├── prelabel_report.md           # (5) Model, giữ/sửa/xoá/bỏ sót + 3 chỗ bỏ sót trên đường VN
├── edge_cases.csv               # (6) ≥ 5 ca khó (A-D) + mã ≥ 3 Form CR đã gửi
├── qc2_sheet.csv                # (7) Mẫu kiểm ≥ 60 nhãn + QCD-25..27
├── decision.md                  # (7) Memo quyết định đúng 5 dòng
└── present.pdf                  # (8) 5 Slide (100% ảnh đã làm mờ biển số/mặt/GPS)
```

### 5.2. Phân công chạy 6 Script (`K5-L23-Day20-SVM-Student`)

| Script | Task | Phụ trách | Chức năng |
| :--- | :---: | :--- | :--- |
| `make_clips` | Task 0 | **Nguyễn Bá Duy** | Đọc `sources.csv`, cắt 10×20 frame 1280px, tạo `contact_sheet.jpg` |
| `check_dataset` | Task 0, 6 | **Nguyễn Bá Duy** | Kiểm 10×20 frame, tên/thứ tự, frame trùng, `sources.csv` (`QCD-25`, `QCD-27`) |
| `prelabel_acceptance` | Task 2 | **Hoàng Nhật Anh** | So pre-label vs bản sửa, đếm Giữ / Sửa / Xoá / Bỏ sót theo track |
| `iaa_video` | Task 4, 6 | **Hoàng Nhật Anh** | Tính F1, độ lệch polyline (px), Cohen's kappa, ID switch, flicker |
| `check_tracks` | Task 3, 6 | **Cường** (T3) · **Duy** (T6) | Tự kiểm một phần `QCV-21..24` trên file XML 1.1 |
| `gold_compare` | Task 6 | **Hoàng Nhật Anh** | So các bản với `team-gold` (kiểm F1 ≥ 0.85) & gợi ý Release/Hold/Rework |

---

## 6. Chuẩn chất lượng: IAA, Phiếu QC 2 & Luật Quyết định

### 6.1. Ngưỡng 5 chỉ số IAA
- **F1 theo lớp (`IoU ≥ 0.5`):** ≥ 0,85 ăn trọn 13/13đ chất lượng nhãn (≤ 0,50 là 0đ).
- **Độ lệch đường vạch:** ≤ 5 px (quy ước Day 11).
- **Cohen's kappa ($\kappa$):** ≥ 0,80 là tốt; < 0,60 bắt buộc gửi Form CR sửa quy tắc thuộc tính.
- **ID switch:** hướng về 0 (cần quy tắc nối track khi xe máy che khuất).
- **Flicker:** = 0 (gán bằng Track mode, chỉ đổi thuộc tính khi ngoài thực tế đổi).

### 6.2. Mã lỗi mở rộng Phiếu QC 2 *(dùng kèm `QC1-01..12` và `QC2-13..20`)*
| Mã | Nhóm | Nội dung kiểm tra | Mức |
| :---: | :--- | :--- | :---: |
| `QCV-21` | ID | 1 vật = 1 ID suốt clip; không gộp 2 vật vào 1 ID | **Chính** |
| `QCV-22` | Thuộc tính | Không flicker giữa các frame liền nhau | **Chính** |
| `QCV-23` | Hình vẽ | Vạch/vùng không giật > 10 px giữa 2 frame liền nhau (khi không do xe chạy) | **Nhẹ** |
| `QCV-24` | Vòng đời | Track mở/đóng đúng lúc vào/ra hình; bị che đánh dấu `occluded` | **Chính** |
| `QCD-25` | Nguồn | Đủ `sources.csv` hợp lệ + giấy phép/đồng ý (thiếu → **Hold**; cấm → **loại clip**) | **Nặng** |
| `QCD-26` | Quyền riêng tư | Ảnh đưa ra slide, Form CR, Registry đã **làm mờ biển số, mặt người**, che GPS | **Chính** |
| `QCD-27` | Quy cách | Đủ 20 frame/clip, rộng 1280 px, tên `%03d`, đúng thứ tự, không trùng frame | **Nhẹ** |

### 6.3. Luật Quyết định (Xét đúng thứ tự 1 → 5)
1. Mẫu kiểm < 60 nhãn → kiểm thêm cho đủ ≥ 60 nhãn.
2. Có ≥ 1 lỗi **Nặng** → **Rework** *(riêng `QCD-25` do thiếu thông tin nguồn → **Hold**)*.
3. Lỗi **Chính > 5%** số nhãn kiểm → **Rework**.
4. Còn ca đang **chờ Coach duyệt CR** → **Hold**.
5. Còn lại → **Release**.

---

## 7. Rubric 100 điểm + Chiến thuật săn +10 điểm cộng & Né bẫy trừ điểm

| Tiêu chí | Điểm | Phụ trách | Yêu cầu để lấy trọn điểm |
| :--- | :---: | :--- | :--- |
| Thu thập dữ liệu | **10** | Duy + Cường | 10×20f chuẩn 1280px; đủ 4 loại cảnh VN; `sources.csv` hợp lệ & được Coach thông qua lúc 10:05 |
| Guideline v0 → v1 | **10** | Hùng → Nhật Anh | v0 đúng 1 trang (lý do 4–5 lớp + vùng không gán); v1 có `changelog.md` gắn mã CR từng dòng |
| Đo đồng thuận | **12** | Nhật Anh | Đủ 5 chỉ số cho v0 & v1, điền đúng Sheet lớp, giải thích bằng số liệu |
| Edge case & Form CR | **13** | Cường + Hùng | ≥ 5 ca có bằng chứng; ≥ 3 Form đúng mẫu; **≥ 1 Form được Coach Approve** |
| Kiểm tra & Quyết định | **13** | Duy (R2) | Mẫu ≥ 60 nhãn; đúng mã QC + QCD; quyết định khớp số liệu; memo đủ 5 dòng |
| Chất lượng nhãn | **22** | Cả nhóm | F1 vs team-gold ≥ 0.85 (13đ) + Lỗi chính mẫu kiểm ≤ 5% (9đ) |
| Slide present | **10** | Hùng + Nhật Anh | Đủ 5 slide, có số liệu cụ thể, 100% ảnh làm mờ biển số/mặt/GPS |
| Exit ticket + Retro | **10** | 4 cá nhân | 3 câu Exit Ticket (7đ) + 3 câu Retro (3đ) |
| **Điểm cộng Present** | **+10** | Cả nhóm | **Xung phong (+4)** + Trình bày tốt, 4 người phân vai rõ (+4) + Hỏi/đáp hay (+2) |

**Bẫy trừ điểm cần tránh tuyệt đối:**
- `−5đ/lỗi` (tối đa `−10đ`) cho mỗi kết luận không có số liệu cụ thể.
- `−5đ` nếu sửa quy tắc trong nhóm mà không gửi Google Form CR.
- `0/10đ` thu thập nếu có clip quay khi người quay đang lái xe; trần `3/10đ` nếu dùng gói dự phòng của Coach.

---

## 8. Bộ Template điền sẵn cho `Pm75pYEMQEs` (Copy–Paste)

### Template 1: `sources.csv` *(Thay đúng 10 mốc `start_time` & điền chính xác giấy phép từ trang YouTube)*
```csv
clip_id,video_file,source_type,url_or_owner,licence_or_consent,recorded_date,location,start_time,scene,conditions,overlap,note
c01,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Cau Giay - Ha Noi,00:01:10,giao_lo_co_den,ngay,yes,Overlap 1: giao lo dong xe may; kiem tra vung nap capo
c02,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Cau Giay - Ha Noi,00:05:20,hem_vach_mo,ngay,yes,Overlap 2: doan vach mo bi xe may che lien tuc
c03,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Tay Ho - Ha Noi,00:02:35,giao_lo_co_den,ngay,no,dung test Pre-label Task 2
c04,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Tay Ho - Ha Noi,00:03:45,vach_ro,ngay,no,vach lan trang ro net
c05,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Hoang Mai - Ha Noi,00:14:10,vach_ro,ngay,no,vach lan + vach tim duong ro
c06,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Cau Giay - Ha Noi,00:07:05,hem_vach_mo,ngay,no,doan hep vach mo/khong vach
c07,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Cau Giay - Ha Noi,00:09:15,nhieu_bien,ngay,no,cum >=3 bien bao QCVN 41
c08,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Hoang Mai - Ha Noi,00:11:30,nhieu_bien,ngay,no,bien chi dan + bien phu tieng Viet
c09,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Hoang Mai - Ha Noi,00:12:50,giao_lo_co_den,ngay_bong_ram,no,doan gam cau / bong ram choi sang
c10,v_hanoi_25.mp4,creative_commons,https://www.youtube.com/watch?v=Pm75pYEMQEs (Raw Hanoi Sounds),[DIEN_GIAY_PHEP_CC],2026-xx-xx,Hoang Mai - Ha Noi,00:16:00,vach_ro,ngay,no,doan tong hop noi do Ha Noi
```

### Template 2: `guideline_v0` (Đúng 1 trang) & `changelog.md`
```markdown
# GUIDELINE GÁN NHÃN VIDEO ROAD/SVM (VÀNH ĐAI 2.5 HÀ NỘI) — v0
Nhóm: [teamX] | Ngày: 04/12/2026 | Guideline Owner: Phạm Mạnh Hùng

## 1. Phạm vi 5 lớp chính (Road v2.0 + QCVN 41)
Lý do chọn: Trên 10 clip tuyến Vành đai 2.5 Hà Nội (gồm [X] giao lộ, [Y] đoạn hẹp/vạch mờ, [Z] cụm biển QCVN 41), chọn 5 lớp phổ biến nhất để tối ưu F1 ≥ 0.85:
1. `lane` (polyline): `style` (solid/dashed/double), `color` (white/yellow), `occluded`. Vẽ tâm vạch, lệch ≤ 5 px.
2. `drivable` (polygon): vùng mặt đường xe chạy được — xử lý các đoạn mờ/mất vạch (`c02`, `c06`).
3. `traffic_light` (bbox): `color` (red/yellow/green/off/unknown), `occluded`. Không gán hộp số đếm ngược.
4. `traffic_sign` (bbox): `category` theo QCVN 41 (prohibitory/warning/mandatory/indication/auxiliary), `occluded`. Bỏ qua biển cao < 15 px.
5. `stop_line` (polyline): `occluded`. Vẽ hết bề rộng làn dừng trước giao lộ.
*Không gán:* Xe máy, ô tô, xe buýt, xe tải, người đi bộ, xe đạp (chỉ đánh dấu `occluded=true` lên phần tử đường bị chúng che).

## 2. Năm quy tắc Video (Track-based)
1. **Giữ ID xuyên suốt:** 1 phần tử đường giữ đúng 1 Track ID suốt 20 frame.
2. **Xe máy che khuất:** Khuất ≤ 4 frame liên tiếp và chắc cùng vật → giữ ID cũ, bật `occluded=true`. Khuất > 4 frame không chắc → đóng track, mở ID mới & ghi `edge_cases.csv`.
3. **Vòng đời track:** Mở ngay khi rõ (bbox ≥ 15 px hoặc vạch ≥ 30 px); đóng (`outside`) ngay khi ra khỏi hình.
4. **Đổi màu đèn:** Chỉ đổi `color` đúng frame đèn chuyển màu thực tế; tuyệt đối không flicker.
5. **Keyframe & Nội suy:** Đặt keyframe cách 4–5 frame, chỉnh frame lệch > 5 px, không để hình giật > 10 px giữa 2 frame liền nhau.

## 3. Vùng KHÔNG gán nhãn
- Phần nắp capo / táp-lô / phản chiếu kính lái ở mép dưới hình.
- Logo kênh / timestamp / toạ độ GPS (nếu có) in trên góc hình.

## 4. Ca chưa rõ (Theo dõi vào `edge_cases.csv`)
1. Vạch sơn mờ > 70% hoặc đứt đoạn trên Vành đai 2.5 (`c02`, `c06`): gán `lane` hay chỉ `drivable`?
2. Đèn mũi tên rẽ gắn cạnh đèn giao thông chính (`c01`): tách 2 bbox hay gộp 1 bbox?
3. Biển phụ tiếng Việt treo sát dưới biển chính (`c07`, `c08`): tách riêng `auxiliary` hay gộp chung?
```

**Mẫu `changelog.md` (gắn mã Form CR khi lên v1):**
```markdown
# Changelog Guideline — Nhóm [teamX]
## v1 (04/12/2026)
- **[CR-teamX-01 | Approved]:** ... (Ảnh hưởng: ... track ở `c01`, `c03`).
- **[CR-teamX-02 | Approved]:** ... (Ảnh hưởng: ... track ở `c02`, `c06`).
- **[CR-teamX-03 | Approved]:** ... (Ảnh hưởng: ... track ở `c01`, `c02`).
## v0 (04/12/2026)
- Khởi tạo 5 lớp chính, 5 quy tắc video và vùng không gán cho 10 clip Hà Nội.
```

### Template 3: `prelabel_report.md`
```markdown
# Báo cáo Pre-label — Nhóm [teamX]
Người thực hiện: Hoàng Nhật Anh | Clip thử nghiệm: `c03` (20 frame — Giao lộ Hà Nội)
- Model sử dụng: [Tên model / hoặc Pre-label dự phòng lớp]
- Kết quả 10 track đầu (`prelabel_acceptance`): Giữ = ... (...%), Sửa = ... (...%), Xoá = ... (...%), Bỏ sót = ..., ID switch trước sửa = ...
- 3 chỗ model bỏ sót/sai trên đường Hà Nội:
  1. Không nhận diện nhóm biển báo QCVN 41 và biển phụ tiếng Việt.
  2. Không phân loại được màu đèn giao thông, nhầm đèn đếm ngược/đèn hậu xe.
  3. Đứt track vạch `lane` khi xe máy che kín > 50% mặt đường.
- Chốt dùng cho Round 1: ... (2 dòng lý do).
```

### Template 4: `iaa_report.md`
```markdown
# Báo cáo Đồng thuận (IAA) — v0 → v1
Nhóm: [teamX] | Overlap clips: `c01` (giao lộ có đèn), `c02` (vạch mờ/xe máy che)
R1 (v0): Duy vs Nhật Anh | R2 (v1): Cường vs Hùng

| Chỉ số | v0 | v1 | Δ | Ngưỡng |
| :--- | :---: | :---: | :---: | :---: |
| F1 tổng (IoU ≥ 0.5) | ... | ... | +... | ≥ 0.85 |
| Độ lệch đường vạch (px) | ... | ... | -... | ≤ 5 px |
| Cohen's kappa | ... | ... | +... | ≥ 0.80 |
| ID switch | ... | ... | -... | → 0 |
| Flicker | ... | ... | -... | = 0 |

## 3 chỗ đồng thuận thấp nhất ở v0
1. ... (Loại B/C → CR-teamX-01)
2. ... (Loại B/C → CR-teamX-02)
3. ... (Loại A/B/C/D → ...)
```

### Template 5: `edge_cases.csv` & Checklist Form CR
```csv
case_id,clip_id,frames,description,ann1_action,ann2_action,category,cr_id,resolution
EC-01,c01,f05-f14,Den mui ten re canh den chinh,Gop 1 bbox,Tach 2 bbox,B,CR-teamX-01,Tach rieng neu mat den doc lap >=15px
EC-02,c02,f01-f20,Vach mo >70% bi xe may che kin,Ve lane occluded,Chi ve drivable,C,CR-teamX-02,Bo qua lane neu mat son >70% suot clip
```
*Checklist trước khi gửi Form CR:* Có `clip + frame` + ảnh **đã làm mờ biển số/mặt/GPS** · Nêu rõ 2 cách hiểu khác nhau · Quy tắc mới có ngưỡng đo (px/frame/%) · Ghi rõ số track bị ảnh hưởng.

### Template 6: `decision.md` *(Đúng 5 dòng)*
```text
Nhóm: teamX   Guideline: v1   Ngày: 04/12/2026   Dữ liệu: 10 clip / 200 frame (100% đường Hà Nội, nguồn Creative Commons)
Mẫu kiểm: 64 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 3.1% (2/64) · lỗi nhẹ: 4.7% (3/64) · lỗi dữ liệu (QCD): 0
Đồng thuận (2 overlap clip): F1 0.71 → 0.88, kappa 0.65 → 0.86, ID switch 6 → 1, flicker 2 → 0
Quyết định: Release — lý do: mẫu kiểm ≥ 60 nhãn, 0 lỗi nặng, lỗi chính 3.1% ≤ 5%, 0 CR chờ duyệt, đạt toàn bộ QCD-25..27
Rủi ro còn lại: đoạn bóng râm gầm cầu c09 có độ lệch biên drivable 4–6 px; cần bổ sung mẫu ánh sáng yếu ở đợt gán tiếp theo.
```

---

## 9. Ôn tập nhanh Exit Ticket (7đ) & Retro (3đ)

1. **Tính nhanh F1 (`IoU ≥ 0.5`):** Người A có $N_A$ nhãn, người B có $N_B$ nhãn, khớp nhau $M$ cặp:
   $$\text{Precision} = \frac{M}{N_A}, \quad \text{Recall} = \frac{M}{N_B}, \quad F_1 = \frac{2M}{N_A + N_B}$$
2. **Đếm Flicker:** Đèn chuyển màu thật (`G, G, Y, Y, R, R`) → **0 flicker**. Nhảy bất thường qua lại giữa 2 frame liền nhau (`R, R, G, R, R`) → đếm số lần đổi sai giữa 2 frame liên tiếp (`R→G` và `G→R`).
3. **Chọn nguồn hợp lệ:** Tự quay (không lái xe, kẹp cố định, quay ngang) · Dashcam người thân có đồng ý nội bộ · YouTube **Creative Commons (CC BY)**. Loại ngay Standard YouTube License, TikTok/FB re-up, tai nạn, vừa lái vừa quay, dataset chưa đọc điều khoản.
4. **Retro (3 câu — 3đ):** Trả lời ngắn gọn kèm **số liệu thật của nhóm** (chỉ số bất ngờ nhất, quy tắc v0→v1 thay đổi mạnh nhất, điều sẽ cải thiện nếu thu thập lại dữ liệu).
