# Báo Cáo Đánh Giá Pre-label — Nhóm `team01`

- **Người thực hiện:** Hoàng Nhật Anh (`HV02`) · **Hỗ trợ đối chiếu GT:** Nguyễn Bá Duy (`HV01`)
- **Clip thử nghiệm:** `c03` (`frames/c03/`, 20 frame @ 5 fps — Giao lộ Hà Nội đang di chuyển, có xe buýt điện cắt ngang che khuất)
- **File đối chiếu mặt đất (Human GT):** [team01_c03_HV01_duy.xml](cvat_export/team01_c03_HV01_duy.xml) (`5` track thật: `4` `traffic_light`, `1` `crosswalk`)

---

## 1. Model sử dụng theo từng lớp

| Lớp nhãn (`cvat_labels_road_v0.json`) | Model Pre-label chạy thử | Khả năng hỗ trợ thực tế |
| :--- | :--- | :--- |
| `traffic_light` | **YOLOv8n** (COCO pretrained, class `9 = traffic light`, `conf = 0.25`, ByteTrack) | Chỉ xuất khung bbox, **không có thuộc tính màu đèn (`color`)** |
| `traffic_sign` | **YOLOv8n** (COCO pretrained, class `11 = stop sign`, `conf = 0.25`) | Chỉ biết biển STOP Mỹ; **bỏ sót 100% biển báo QCVN 41 Việt Nam** |
| `lane`, `drivable`, `crosswalk` | Không có trong COCO pretrained *(chưa chạy YOLOP/SegFormer do không thuộc bộ trọng số COCO)* | **Bỏ sót 100%** trên `c03` — phải vẽ tay hoàn toàn |

---

## 2. Kết quả đánh giá trên các track đầu tiên (`prelabel_acceptance` trên `c03`)

Chạy thực tế `YOLOv8n + ByteTrack` trên đủ 20 frame của `c03` cho ra **3 track dự đoán** (so với **5 track GT**):

| Track dự đoán (Model) | Lớp | Số frame phát hiện | Khớp GT | IoU trung bình | Phân loại | Lý do |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `Pred#1000` | `traffic_light` | 9 | `GT#0` (20f) | `0.726` | **Sửa (`edit`)** | Thiếu thuộc tính `color`, đứt track khi xe buýt che, phải nội suy thêm 11 frame |
| `Pred#1` | `traffic_light` | 4 | `GT#0` (20f) | `0.668` | **Sửa (`edit`)** | Bị **ID switch** tách khỏi `Pred#1000` trên cùng `GT#0` sau khi xe buýt chạy qua |
| `Pred#1001` | `traffic_light` | 1 | `GT#1` (20f) | `0.797` | **Sửa (`edit`)** | Chỉ bắt được đúng 1/20 frame, thiếu thuộc tính `color` |
| *(Không phát hiện)* | `traffic_light` | 0 | `GT#2`, `GT#3` | — | **Bỏ sót (`missed`)** | 2 cụm đèn giao thông xa hơn phía giao lộ bị bỏ sót hoàn toàn |
| *(Không phát hiện)* | `crosswalk` | 0 | `GT#4` (11f) | — | **Bỏ sót (`missed`)** | Model COCO không có lớp vạch qua đường (`crosswalk`) |

### Tổng hợp chỉ số Pre-label (`c03`)
- **Giữ (`accept`):** `0 / 3` (**`0.0%`**)
- **Sửa (`edit`):** `3 / 3` (**`100.0%`**) — dù IoU hộp đạt `0.67–0.80` nhưng thiếu màu đèn và đứt đoạn theo thời gian
- **Xoá (`delete`):** `0 / 3` (**`0.0%`**)
- **Bỏ sót (`missed`):** **`3 / 5` track GT (`60.0%`)** (`2 traffic_light` xa + `1 crosswalk`)
- **Số ID switch trước khi sửa:** **`1`** (`GT#0` bị chia thành 2 track `Pred#1000` và `Pred#1` khi xe buýt điện cắt ngang)

---

## 3. Ba chỗ model bỏ sót / sai trên cảnh giao thông Hà Nội *(đã đưa vào `edge_cases.csv` — `EC-07`)*

1. **Bỏ sót 100% vạch qua đường (`crosswalk`), vạch làn (`lane`) và vùng xe chạy (`drivable`):** Model object detector học trên COCO không nhận diện phần tử mặt đường (`c03 f00–f10`, `GT#4`).
2. **Không phân loại được màu đèn giao thông (`traffic_light.color`) & bỏ sót 2/4 đèn giao thông ở xa (`GT#2`, `GT#3`):** Dù bắt đúng khung `GT#0` (`IoU = 0.726`) nhưng người gán vẫn phải kiểm và đặt màu đèn thủ công.
3. **Đứt track & gây ID switch (`1` lần trên `GT#0`) khi xe buýt điện cắt ngang che khuất:** Tỉ lệ phát hiện chỉ đạt 9/20 và 1/20 frame trên 2 đèn có bắt được, đòi hỏi nối ID và vẽ keyframe lại từ đầu.

---

## 4. Chốt phương án dùng cho Round 1 *(2 dòng lý do)*

- **Chốt:** Không dùng kết quả pre-label tự động của `YOLOv8n` COCO làm đầu vào hàng loạt; cả 4 thành viên **vẽ trực tiếp bằng Track mode + Keyframe + Nội suy** trên CVAT (chỉ tham khảo nhanh vị trí đèn ở `c03`).
- **Lý do:** Tỉ lệ giữ nguyên đạt `0%` (`0/3`), phải sửa `100%` (`3/3`), bỏ sót tới `60%` track GT (`3/5`) kèm `1` ID switch — tự đặt 4–5 keyframe/clip cho tốc độ nhanh và sạch lỗi hơn sửa khung đứt đoạn của model.
