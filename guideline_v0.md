# Guideline Gán Nhãn Video Road/SVM — v0 (Tóm tắt 1 trang)

**Nhóm:** `team01` (Nguyễn Bá Duy, Hoàng Nhật Anh, Nguyễn Đức Cường, Phạm Mạnh Hùng) | **Ngày:** 04/12/2026 | **Guideline Owner R1:** Phạm Mạnh Hùng *(R2 đổi vai: Hoàng Nhật Anh)* | **Trạng thái:** Dự thảo v0 *(khớp `cvat_labels_road_v0.json`, chờ gán thử 3 frame & Form CR)*

## 1. Phạm vi 5 lớp chính (`cvat_labels_road_v0.json`)

Bộ 10 clip Hà Nội gồm 3 `giao_lo_co_den` (`c01`, `c03`, `c10`), 2 `vach_ro` (`c04`, `c05`), 2 `hem_vach_mo` (`c02`, `c06`), 3 `nhieu_bien` (`c07`, `c08`, `c09` **ban đêm**). Nhóm chọn **5 lớp trọng tâm** trong 9 lớp Road v2.0 (tạm không gán `road_curb`, `stop_line`, `road_arrow`, `road_text` ở v0).

| Lớp / Hình học | Quy ước gán v0 | Thuộc tính trong JSON |
| --- | --- | --- |
| `lane` / Polyline | Bám tâm vạch sơn; không tự vẽ làn ở đoạn không có vạch (`c06`). | `style`: `solid` / `dashed` / `double` / `other`; `color`: `white` / `yellow` *(cố định)* |
| `drivable` / Polygon | Vùng mặt đường xe chạy được; loại vỉa hè, đảo, dải phân cách. | Không có thuộc tính tùy chỉnh |
| `traffic_light` / Rect | Khung sát cụm đèn; không ôm cột, không nhầm đèn xe/đếm ngược. | `color`: `red` / `yellow` / `green` / `off` / `unknown` (**`mutable=true`**, đổi theo frame) |
| `traffic_sign` / Rect | Khung sát mặt biển QCVN 41 (gồm giá long môn `c09`); không đoán khi quá mờ. | `category`: `prohibitory` / `warning` / `mandatory` / `indication` / `auxiliary` *(cố định)* |
| `crosswalk` / Polygon | Bao toàn cụm sọc cùng lối qua đường; không nhầm vạch dừng. | Không có thuộc tính tùy chỉnh |

*Lưu ý:* `occluded` là cờ CVAT (`Q`), không thêm thuộc tính trùng tên. Luôn kiểm tra lại giá trị mặc định trước khi lưu.

## 2. Năm quy tắc video (Track-based)

1. **Giữ ID:** 1 phần tử = 1 Track ID suốt 20 frame (`QCV-21`). Dùng keyframe (gợi ý `0/4/9/14/19`) + nội suy rồi rà đủ 20 frame.
2. **Bị xe che:** Bật `occluded` (`QCV-24`). Hiện lại và chắc cùng vật → giữ ID cũ; không chắc → mở ID mới + ghi `edge_cases.csv`. Không tự đặt giới hạn 4 frame khi chưa duyệt CR.
3. **Đóng track:** Bật `outside` tại frame đầu phần tử ra khỏi hình (`QCV-24`); không kéo nhãn qua frame vắng vật.
4. **Mở track:** Bắt đầu khi nhận diện rõ phần tử/lớp; vật mới dùng ID mới. Không tự áp ngưỡng chưa duyệt (`15 px`, `30 px`, `> 70%`).
5. **Thuộc tính & mượt hình:** Chỉ đổi `traffic_light.color` khi đèn đổi màu thật (0 flicker, `QCV-22`). Hình vẽ không giật > 10 px giữa 2 frame liền nhau (`QCV-23`). Mục tiêu độ lệch polyline trung bình ≤ 5 px.

## 3. Vùng không gán & Quyền riêng tư (`QCD-26`)

- Không gán xe máy, ô tô, xe buýt, xe tải, xe đạp, người đi bộ; chữ giờ/tốc độ/GPS, nắp capo, táp-lô, phản chiếu kính và **logo YouTube nhỏ góc dưới phải ở clip ban đêm `c09`**.
- Dữ liệu chỉ dùng nội bộ lớp. Mọi ảnh đưa lên slide, Form CR hoặc Registry chung phải **làm mờ biển số, mặt người và che GPS**.

## 4. Ca còn mở & Quản lý thay đổi

(1) Vạch mờ/ban đêm bị xe máy che (`c02`, `c06`, `c09`) khi nào ngừng vẽ `lane` và nối ID; (2) Vạch đôi (`double`) vẽ 1 hay 2 polyline; (3) `drivable` sau vật che; (4) Đèn mũi tên tách hay gộp; (5) Biển phụ tiếng Việt (`auxiliary`) & cụm biển giá long môn (`c09`) tách/gộp thế nào.  
*Gán độc lập trên 2 cặp overlap (`c01`: Duy ↔ Nhật Anh; `c02`: Cường ↔ Hùng; 60f/người). Mọi thay đổi đi qua Form CR; chỉ lập `guideline_v1.pdf` + `changelog.md` gắn mã CR sau khi Coach duyệt.*

*(Chi tiết đối chiếu: [GUIDELINE.md](GUIDELINE.md).)*
