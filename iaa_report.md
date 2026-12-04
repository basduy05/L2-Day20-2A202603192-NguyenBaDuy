# Báo Cáo Đồng Thuận (IAA) & Đối Chiếu `team-gold` — Nhóm `team01`

- **Người thực hiện:** Hoàng Nhật Anh (`HV02`) · **Ngày:** 04/12/2026
- **Overlap clips (Round 1 — v0):**
  - **`c01`** (`giao_lo_co_den`, ban ngày): Nguyễn Bá Duy (`HV01`) vs Hoàng Nhật Anh (`HV02`)
  - **`c02`** (`nhieu_bien` — gầm cầu vượt nhiều biển QCVN 41, ban ngày): Nguyễn Đức Cường (`HV03`) vs Phạm Mạnh Hùng (`HV04`)

---

## 1. Bảng kết quả Đồng thuận Round 1 (`v0`) — Đủ 5 chỉ số

| Cặp so sánh (`v0`) | Loại cảnh | F1 tổng (`IoU ≥ 0.5`) | Độ lệch `lane` (px) | Cohen's kappa ($\kappa$) | ID switch | Flicker |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`c01`:** Duy vs Nhật Anh | `giao_lo_co_den` | **0.414** | N/A *(Duy chưa vẽ `lane`)* | **0.789** | 0 | 1 |
| **`c02`:** Cường vs Hùng | `nhieu_bien` (gầm cầu vượt) | **0.717** | **5.08 px** | **0.715** | 0 | 0 |
| **Trung bình nhóm (`v0`)** | 2 overlap clip | **0.566** | **5.08 px** | **0.752** | **0** | **1** |
| *Ngưỡng tham chiếu* | *`Lab_Day_20.html` Task 4* | *Gần 1 (gold ≥ 0.85)* | *≤ 5.0 px* | *≥ 0.80 tốt; < 0.60 gửi CR* | *→ 0* | *= 0* |

### Chi tiết F1 theo từng lớp & Cohen's kappa theo từng thuộc tính (`v0`)

| Lớp / Thuộc tính | `c01` (Duy vs Nhật Anh) | `c02` (Cường vs Hùng) | Nhận xét nguyên nhân |
| :--- | :---: | :---: | :--- |
| `drivable` (F1) | `0.800` | `1.000` | Rất cao; `c01` lệch nhẹ do Nhật Anh tách 3 vùng, Duy gộp 2 vùng |
| `lane` (F1) | **`0.000`** | `0.767` *(lệch `5.08 px`)* | `c01`: Duy không vẽ vạch mờ giữa ngã tư, Nhật Anh vẽ 2 vạch (`CR-team01-02`) |
| `traffic_sign` (F1) | **`0.000`** | `0.718` | `c01`: Duy vẽ 2 biển xa phía BIDV, Nhật Anh bỏ qua (`CR-team01-02`) |
| `traffic_light` (F1) | **`0.316`** | **`0.000`** | `c01`: khác phạm vi đèn xa & đèn mũi tên phụ; `c02`: Cường vẽ 2 đèn xa, Hùng bỏ (`CR-team01-01`) |
| `crosswalk` (F1) | **`0.302`** | — *(không có)* | `c01`: khác số khung thời gian xuất hiện vạch qua đường ở mép ảnh |
| `traffic_light.color` ($\kappa$) | `0.789` | — | Tốt, chỉ mất điểm do 1 flicker `unknown→green` ở `c01` T5 của Duy |
| `lane.style` / `lane.color` ($\kappa$) | — | `1.000` / `1.000` | Đồng thuận tuyệt đối 100% giữa Cường & Hùng |
| `traffic_sign.category` ($\kappa$) | — | **`0.000`** | **Bẫy "F1 cao (0.718) nhưng Kappa = 0"**: Hùng để nguyên mặc định `prohibitory` cho cả 4 biển; Cường gán sai `indication` cho biển `4.75m` và mũi tên xanh tròn (`CR-team01-03`) |

---

## 2. Top 3 chỗ đồng thuận thấp nhất ở `v0` (chuyển sang Task 5 & Form CR)

1. **`traffic_sign.category` trên `c02` ($\kappa = 0.000$ dù F1 = `0.718`)** — Phân loại: **Loại A + B** → **`CR-team01-03`** (bổ sung bảng tra nhanh 5 nhóm QCVN 41 & checklist chống để nguyên giá trị mặc định `prohibitory`).
2. **Phạm vi gán `lane` mờ & `traffic_sign` ở xa trên `c01` (F1 = `0.000`) + độ lệch vạch `5.08 px` trên `c02`** — Phân loại: **Loại B** → **`CR-team01-02`** (chốt ngưỡng nhìn thấy tối thiểu & quy tắc tâm vạch đôi `double`).
3. **Phạm vi gán `traffic_light` xa & đèn mũi tên phụ trên `c01` (F1 = `0.316`) và `c02` (F1 = `0.000`)** — Phân loại: **Loại B** → **`CR-team01-01`** (chốt quy tắc gán đèn hướng camera & tách bbox đèn mũi tên độc lập).

---

## 3. Đối chiếu `team-gold` (`gold_compare`) & Trạng thái `v1` (Round 2)

Nhóm đã xây dựng bản chuẩn thống nhất (`team01_c01_gold.xml`: 13 track, 179 hình, `0` lỗi ID, `0` flicker; `team01_c02_gold.xml`: 14 track, 280 hình, `0` lỗi ID, `0` flicker) bằng cách hợp nhất các track đồng thuận từ R1, sửa lỗi flicker `c01` T5 và chuẩn hóa nhóm biển QCVN 41 theo `CR-team01-01..03`:

| File bản gán R1 so với `team-gold` | F1 vs `team-gold` | Kappa vs `team-gold` | Độ lệch `lane` vs `team-gold` | Ghi chú |
| :--- | :---: | :---: | :---: | :--- |
| `team01_c01_HV01_duy.xml` vs `team01_c01_gold.xml` | **0.881** | 0.943 | N/A | Thiếu 2 vạch `lane` & đèn mũi tên phụ |
| `team01_c01_HV02_anh.xml` vs `team01_c01_gold.xml` | **0.598** | 0.980 | 0.00 px | Thiếu 2 biển & 2 đèn xa bên kia giao lộ |
| `team01_c02_HV03_cuong.xml` vs `team01_c02_gold.xml` | **1.000** | 0.843 | 0.00 px | Cần sửa 2 thuộc tính biển `4.75m` (`prohibitory`) & mũi tên xanh (`mandatory`) |
| `team01_c02_HV04_hung.xml` vs `team01_c02_gold.xml` | **0.717** | 0.715 | 5.08 px | Cần sửa thuộc tính mặc định `prohibitory` & bổ sung 2 đèn, 3 biển |
| **Trung bình F1 R1 so với `team-gold`** | **0.799** | **0.870** | **2.54 px** | *(Sẽ nâng lên ≥ 0.85 sau khi chạy Round 2 theo v1 khi Coach duyệt 3 CR)* |

> **Ghi chú minh bạch về `v1`:** 3 Form CR (`CR-team01-01..03`) hiện đang ở trạng thái **chờ Coach duyệt (`Pending`)**. Sau khi Coach đánh dấu `Approve`, cặp Round 2 đổi chéo (`Duy + Nhật Anh` sửa `c02`, `Cường + Hùng` sửa `c01`) sẽ xuất 4 file `_r2.xml` để đo dòng **`v1`** cuối cùng.
