# Guideline video Road/SVM

**Phiên bản:** v0 | **Ngày:** 04/12/2026

**Thành viên:** Nguyễn Bá Duy / Hoàng Nhật Anh / Nguyễn Đức Cường / Phạm Mạnh Hùng

**Guideline Owner R1:** Phạm Mạnh Hùng

**Phạm vi:** 5 lớp theo `cvat_labels_road_v0.json`

> **DỰ THẢO:** Chưa gán thử hoặc có xác nhận Coach. Quy ước hình học là đề xuất v0; cần đối chiếu Road v2.0 (chưa có trong repo) và kiểm đủ thuộc tính trước khi chốt.

## 1. Phạm vi và lý do chọn lớp

Ảnh mẫu `c04`/`c05` có vạch rõ; `c01`/`c03` có giao lộ, đèn và crosswalk; `c02`/`c07` có biển; `c06` ít vạch nên cần drivable. Chọn `crosswalk` để khớp JSON hiện tại; không dùng `stop_line` trong v0.

| Lớp / hình học | Quy ước v0 đề xuất | Thuộc tính trong JSON |
| --- | --- | --- |
| `lane` / Polyline | Bám tâm vạch sơn; không tự vẽ làn khi không có vạch. Cách gom vạch đứt/đôi: cần chốt. | `style`: `solid` / `dashed` / `double` / `other`; `color`: `white` / `yellow`. Cả hai cố định theo track. |
| `drivable` / Polygon | Mặt đường nhìn thấy có thể chạy xe; loại vỉa hè, đảo, dải phân cách. Phần sau vật che: cần chốt. | Không có thuộc tính tùy chỉnh. |
| `traffic_light` / Rectangle | Khung sát cụm đèn; không ôm cột, không nhầm đèn xe hoặc bảng đếm ngược. Tách/gộp đèn: cần chốt. | `color`: `red` / `yellow` / `green` / `off` / `unknown`; đổi theo frame. Không rõ màu: `unknown`; xác định tắt: `off`. |
| `traffic_sign` / Rectangle | Khung sát mặt biển; không ôm cột, quảng cáo. Không chắc nhóm biển: ghi ca khó, không đoán. | `category`: `prohibitory` / `warning` / `mandatory` / `indication` / `auxiliary`; cố định theo track. |
| `crosswalk` / Polygon | Đề xuất một vùng bao cụm sọc của cùng lối qua đường; không nhầm vạch dừng. Cần đối chiếu Road v2.0. | Không có thuộc tính tùy chỉnh. |

**Kiểm từng giá trị mặc định trước khi lưu.** `occluded` là cờ CVAT, không thêm thuộc tính trùng tên.

## 2. Năm quy tắc video

1. **Giữ ID:** Một phần tử = một ID trong clip. Dùng Track, keyframe + nội suy, kiểm mọi frame. Gợi ý ảnh `001/005/010/015/020` = CVAT `0/4/9/14/19` khi task bắt đầu từ 0; thêm keyframe khi cần.
2. **Bị che:** Bật `occluded` trên phần tử đường bị xe che. Hiện lại và chắc cùng vật: giữ ID; không chắc: ID mới + ghi log. Không coi che là ra khỏi ảnh; che kín không xác định biên thì ghi ca cần chốt, không bịa hình.
3. **Đóng track:** `outside` tại frame đầu phần tử thực sự ra khỏi hình; kiểm frame cuối còn trong hình. Không kéo nhãn qua frame vắng vật.
4. **Mở track:** Bắt đầu khi nhận biết được phần tử/lớp; vật mới dùng ID mới. Đề HTML chưa quy định ngưỡng 15 px, 30 px hay giới hạn che 4 frame; chưa tự áp dụng các mốc trong mẫu kế hoạch.
5. **Đổi thuộc tính:** Chỉ đổi `color` đúng frame đèn đổi thật; không flicker. Kiểm hình nhảy > 10 px khi không do chuyển động thật (`QCV-23`). Mục tiêu độ lệch polyline trung bình giữa hai người ≤ 5 px.

## 3. Không gán và quyền riêng tư

Không gán xe hoặc người; chữ giờ/tốc độ/GPS, logo in trên ảnh; capo, táp-lô, phản chiếu, vết bẩn kính. Xác định vùng loại trừ theo clip. Dữ liệu dùng nội bộ; ảnh lên slide/Form/bảng chung phải làm mờ biển số, mặt người và che GPS.

## 4. Ca cần chốt và bước tiếp theo

Vạch mờ/đứt/đôi và nối ID sau che; drivable sau vật che; cụm đèn/mũi tên; biển chính + phụ, biển khó đọc; crosswalk toàn cụm hay từng sọc. Đây là câu hỏi thử nhãn, chưa phải ca bất đồng đã đo.

Gán thử 3 frame khác nhau, ghi log có clip/frame thật. Overlap `c01`/`c02` làm độc lập. Đổi quy tắc qua Form CR; chỉ lập v1 và changelog gắn mã CR sau kết quả duyệt Coach. Chưa điền IAA/QC hoặc kết luận Release khi chưa đo.

---

**Nguồn:** `Lab_Day_20.html` (Task 1/3/5, mục 7) + JSON/README repo. Chi tiết đối chiếu repo: [GUIDELINE.md](GUIDELINE.md).
