# Guideline Gán Nhãn Video Road/SVM — v1 (Cập nhật từ 3 Form CR)

**Nhóm:** `team01` (Nguyễn Bá Duy, Hoàng Nhật Anh, Nguyễn Đức Cường, Phạm Mạnh Hùng) | **Ngày:** 04/12/2026 | **Guideline Owner R2:** Hoàng Nhật Anh | **Trạng thái:** Bản v1 gắn mã `CR-team01-01..03` *(chờ Coach đánh dấu `Approve` để áp dụng Round 2)*

## 1. Phạm vi 5 lớp chính & Bảng tra cứu QCVN 41 (`CR-team01-03`)

Giữ nguyên 5 lớp trong `cvat_labels_road_v0.json` trên 10 clip Hà Nội (200 frame, gồm 1 clip ban đêm `c09`). Bổ sung bảng tra nhanh **5 nhóm `traffic_sign.category`** để khắc phục lỗi `kappa = 0.000` ở `c02`:

| Lớp / Hình học | Quy tắc v1 cập nhật | Thuộc tính & Giá trị bắt buộc |
| :--- | :--- | :--- |
| `lane` / Polyline | **[CR-team01-02]** Chỉ vẽ khi còn **≥ 2 đoạn vạch đứt hoặc 1 đoạn vạch liền nhìn rõ sơn**. Vạch đơn vẽ tâm vạch; **vạch đôi (`double`) vẽ 1 polyline dọc trục giữa khe hở 2 vạch** (giữ lệch ≤ 5 px). | `style`: `solid` / `dashed` / `double` / `other` · `color`: `white` / `yellow` *(cố định)* |
| `drivable` / Polygon | Khoanh vùng mặt đường nhìn thấy xe chạy được; không tách vụn polygon trong cùng 1 nhánh đường liền mạch. | Không có thuộc tính tùy chỉnh |
| `traffic_light` / Rect | **[CR-team01-01]** Gán mọi đèn hướng mặt về camera điều khiển chiều đi (kể cả bên kia ngã tư nếu thấy rõ vỏ đèn). **Đèn mũi tên trong vỏ hộp tách biệt → tách 1 bbox riêng**; không gán bảng đếm ngược. | `color`: `red` / `yellow` / `green` / `off` / `unknown` (**`mutable=true`**). Khi bị che nhẹ giữ màu cũ + bật cờ `occluded` *(chống flicker `QCV-22`)*. |
| `traffic_sign` / Rect | **[CR-team01-02 & 03]** Chỉ gán **mặt trước biển** nhận diện được hình dạng/màu QCVN 41 (bỏ mặt lưng biển). **Bắt buộc kiểm lại thuộc tính khác mặc định `prohibitory` trước khi đóng track:**<br>• Tròn viền đỏ nền trắng (`4.75m` P.117, cấm xe) → `prohibitory`<br>• Tam giác viền đỏ nền vàng → `warning`<br>• Tròn nền xanh dương (mũi tên R.301) → `mandatory`<br>• Chữ nhật/vuông nền xanh dương (`LẠC LONG QUÂN` I.414, đi bộ I.423) → `indication`<br>• Chữ nhật nền trắng chữ đen dưới biển chính → `auxiliary` | `category`: `prohibitory` / `warning` / `mandatory` / `indication` / `auxiliary` *(cố định)* |
| `crosswalk` / Polygon | Bao toàn bộ cụm sọc của cùng 1 lối qua đường; bắt đầu ở frame đầu nhìn rõ vạch sơn. | Không có thuộc tính tùy chỉnh |

## 2. Năm quy tắc video (Track-based)

1. **Một phần tử = một Track ID (`QCV-21`):** Dùng Track + Keyframe (`0/4/9/14/19`) + Nội suy, rà đủ 20 frame.
2. **Che khuất (`occluded`, `QCV-24`):** Xe máy/xe buýt che tạm thời → bật cờ `occluded` (`Q`), **không đổi màu đèn sang `unknown`/`off`** để tránh flicker (`QCV-22`). Hiện lại chắc cùng vật → giữ nguyên ID cũ.
3. **Kết thúc track (`outside`):** Bật `outside` đúng frame đầu phần tử ra khỏi ảnh.
4. **Mở track mới:** Mở khi nhận diện rõ phần tử/lớp theo quy tắc `CR-team01-01..02`.
5. **Ổn định hình vẽ & thuộc tính:** Flicker = 0 (`QCV-22`), giật hình ≤ 10 px giữa 2 frame liền nhau (`QCV-23`), độ lệch polyline mục tiêu ≤ 5 px.

## 3. Vùng không gán & Quyền riêng tư (`QCD-26`)

- Không gán xe máy, ô tô, xe buýt, người đi bộ; chữ giờ/tốc độ/GPS, nắp capo, phản chiếu kính và **logo YouTube nhỏ góc dưới phải ở clip ban đêm `c09`** *(đã ghi `sources.csv.note`)*.
- 100% ảnh đưa vào Slide, Form CR, Registry chung phải **làm mờ biển số xe, mặt người nhìn rõ và che GPS** (xem `evidence_blurred/`).

## 4. Tóm tắt thay đổi `v0 → v1`
Xem chi tiết từng mã CR tại [changelog.md](changelog.md) (`CR-team01-01`, `CR-team01-02`, `CR-team01-03`).
