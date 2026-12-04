# Guideline gán nhãn video Road/SVM — v0

Ngày soạn: 04/12/2026. Nhóm (`team01`): Nguyễn Bá Duy (`HV01`), Hoàng Nhật Anh (`HV02`), Nguyễn Đức Cường (`HV03`), Phạm Mạnh Hùng (`HV04`). Guideline Owner Round 1: Phạm Mạnh Hùng (Round 2 đổi vai sang Hoàng Nhật Anh).

**Trạng thái: dự thảo v0, khớp 100% 5 lớp trong `cvat_labels_road_v0.json` và bộ 10 clip (có clip ban đêm `c09`), chờ gán thử 3 frame & Form CR để lên v1.** Bản tóm tắt 1 trang: [guideline_v0.md](guideline_v0.md).

## 1. Phạm vi và lý do chọn 5 lớp chính (Road v2.0 + QCVN 41)

Chỉ gán phần tử đường, trên mọi frame của clip liên tục 4 giây, 5 fps (`20 frame/clip`, rộng `1280 px`). Đề `Lab_Day_20.html` (Mục 3) liệt kê 9 lớp Road v2.0 (`lane`, `road_curb`, `crosswalk`, `drivable`, `traffic_light`, `traffic_sign`, `stop_line`, `road_arrow`, `road_text`) và cho phép mỗi nhóm chọn **4–5 lớp chính** có lý do.

Trên bộ 10 clip Hà Nội của nhóm (3 `giao_lo_co_den`: `c01`, `c03`, `c10`; 2 `vach_ro`: `c04`, `c05`; 2 `hem_vach_mo`: `c02`, `c06`; 3 `nhieu_bien`: `c07`, `c08`, `c09` — trong đó **`c09` là cảnh ban đêm**):
- Chọn đúng **5 lớp trọng tâm** trong `cvat_labels_road_v0.json`: **`lane`, `drivable`, `traffic_light`, `traffic_sign`, `crosswalk`**.
- Tạm không gán 4 lớp còn lại (`road_curb`, `stop_line`, `road_arrow`, `road_text`) ở v0 để đảm bảo tốc độ và độ đồng thuận trong 30 phút Round 1.

| Lớp / hình học CVAT | Quy ước gán v0 | Thuộc tính trong `cvat_labels_road_v0.json` |
| --- | --- | --- |
| `lane` / `polyline` | Bám tâm vạch sơn thực tế; không tự vẽ làn ở đoạn không có vạch (`c06`). Cách gom vạch đứt và biểu diễn vạch đôi (`double`) kiểm lại khi gán thử 3 frame. | • `style`: `solid` / `dashed` / `double` / `other` *(cố định)*<br>• `color`: `white` / `yellow` *(cố định)* |
| `drivable` / `polygon` | Khoanh phần mặt đường nhìn thấy xe chạy được; loại vỉa hè, đảo giao thông, dải phân cách. Phần sau vật che không tự bịa biên; nếu phân vân thì ghi edge case. | Không có thuộc tính tùy chỉnh. |
| `traffic_light` / `rectangle` | Khung sát cụm đèn tín hiệu; không ôm cột, không nhầm đèn hậu/đèn pha xe máy ban đêm (`c09`) hay bảng đếm ngược. | • `color`: `red` / `yellow` / `green` / `off` / `unknown` (**`mutable=true` — đổi theo frame khi đèn đổi thật**). Không rõ màu dùng `unknown`; chỉ dùng `off` khi xác định đèn tắt. |
| `traffic_sign` / `rectangle` | Khung sát mặt biển QCVN 41 (kể cả giá long môn ban đêm ở `c09`); không ôm cột hay quảng cáo. Không đoán nhóm biển khi quá mờ — ghi edge case. | • `category`: `prohibitory` (cấm) / `warning` (cảnh báo) / `mandatory` (hiệu lệnh) / `indication` (chỉ dẫn) / `auxiliary` (biển phụ) *(cố định)* |
| `crosswalk` / `polygon` | Khoanh vùng vạch qua đường (đề xuất 1 polygon bao toàn cụm sọc cùng lối qua đường); không nhầm vạch dừng `stop_line`. | Không có thuộc tính tùy chỉnh. |

> **Lưu ý:** `occluded` là cờ có sẵn của hình/track trên CVAT (phím `Q`), không thêm thuộc tính tùy chỉnh trùng tên. Luôn kiểm tra và đổi lại giá trị mặc định (`dashed`, `white`, `red`, `prohibitory`) cho đúng thực tế ảnh trước khi lưu.

## 2. Năm quy tắc video (Track-based)

1. **Một phần tử = một ID xuyên suốt:** Luôn dùng **Track** (không vẽ Shape rời). Một phần tử giữ đúng 1 ID suốt 20 frame; không gộp 2 vật vào 1 ID (`QCV-21`). Đặt keyframe (gợi ý `0 / 4 / 9 / 14 / 19`, ứng ảnh `001 / 005 / 010 / 015 / 020`), để CVAT nội suy rồi rà lại đủ 20 frame và thêm keyframe tại mọi vị trí hình lệch.
2. **Xử lý khi bị xe máy/ô tô che khuất:** Bật cờ `occluded` trên phần tử đường bị che (`QCV-24`). Khi hiện lại và **chắc cùng phần tử** → giữ ID cũ; nếu **không chắc** → mở ID mới và ghi clip, frame, lý do vào `edge_cases.csv`. Đề không ấn định sẵn giới hạn "4 frame" — nếu cần chốt ngưỡng nối track thì gửi Form CR cho Coach duyệt ở Task 5.
3. **Kết thúc track (`outside`):** Bật `outside` tại đúng frame đầu tiên phần tử thực sự ra khỏi khung hình (`QCV-24`); không kéo nhãn qua frame vắng vật.
4. **Mở track mới:** Bắt đầu tại frame đầu tiên xác định rõ phần tử và lớp; phần tử mới dùng ID mới. Không tự áp đặt các ngưỡng chưa có trong đề (`15 px`, `30 px`, `vạch mờ > 70%`) trước khi gửi Form CR.
5. **Thuộc tính theo thời gian & độ mượt hình vẽ:** Chỉ đổi `traffic_light.color` tại đúng frame đèn đổi màu thật; các thuộc tính cố định giữ nguyên suốt track, không flicker (`QCV-22`). Kiểm tra hình vẽ không giật **> 10 px** giữa 2 frame liền nhau khi không do xe di chuyển (`QCV-23`). Mục tiêu độ lệch đường vạch trung bình giữa hai người là **≤ 5 px** (quy ước Day 11).

## 3. Vùng không gán nhãn & Quyền riêng tư (`QCD-26`)

- **Không gán:** Xe máy, ô tô, xe buýt, xe tải, xe đạp, người đi bộ; chữ giờ, tốc độ, tọa độ GPS, nắp capo, táp-lô, phản chiếu/vết bẩn kính lái, và **logo YouTube nhỏ góc dưới phải ở clip ban đêm `c09`**.
- **Quyền riêng tư:** Dữ liệu chỉ dùng nội bộ lớp, không đăng công khai. Mọi ảnh đưa lên **Slide Present, Google Form CR hoặc Edge Case Registry chung** bắt buộc **làm mờ biển số xe, làm mờ mặt người nhìn rõ và che tọa độ GPS**.

## 4. Ca cần chốt khi gán thử 3 frame & Phân công 60 frame/người

- **Câu hỏi mở chuẩn bị cho bước gán thử 3 frame (Task 1):** (1) Vạch mờ/ban đêm bị xe máy che (`c02`, `c06`, `c09`) khi nào ngừng vẽ `lane` và giới hạn nối ID; (2) `lane` vạch đôi (`double`) vẽ 1 hay 2 polyline; (3) `drivable` phần đường sau vật che; (4) `traffic_light` cụm đèn mũi tên tách hay gộp; (5) `traffic_sign` biển phụ tiếng Việt (`auxiliary`) và cụm biển giá long môn ban đêm (`c09`) tách hay gộp; (6) `crosswalk` bao toàn cụm hay tách theo dải phân cách.
- **Phân công chia đều 60 frame/người (Round 1 — 12 Job):**
  - Cặp Overlap 1 (`c01` — `giao_lo_co_den`): **Duy** (`c01`, `c09` ban đêm, `c03`) ↔ **Nhật Anh** (`c01`, `c04`, `c06`) — làm độc lập, đo IAA `c01`.
  - Cặp Overlap 2 (`c02` — `hem_vach_mo`): **Cường** (`c02`, `c05`, `c07`) ↔ **Hùng** (`c02`, `c08`, `c10`) — làm độc lập, đo IAA `c02`.
- **Round 2 (Đổi vai & Đổi chéo overlap — 20 frame/người):** **Duy & Nhật Anh** sửa độc lập `c02` theo v1 (`Cường` chốt `c02_gold`); **Cường & Hùng** sửa độc lập `c01` theo v1 (`Duy` chốt `c01_gold` + QC 2 ≥ 60 nhãn + `decision.md`; `Nhật Anh` hoàn thiện `guideline_v1.pdf` + `changelog.md` + IAA `v0 → v1`).
- **Quản lý thay đổi:** Không sửa quy tắc bằng miệng (`−5đ`). Mọi thay đổi (loại B/C) đi qua Google Form CR; chỉ lập `guideline_v1.pdf` + `changelog.md` gắn mã CR sau khi có kết quả duyệt của Coach.
