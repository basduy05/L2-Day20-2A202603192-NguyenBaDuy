# Changelog Guideline — Nhóm `team01`

## v1 (Dự thảo cập nhật sau Task 5 — 04/12/2026)

> *Lưu ý trạng thái: Các quy tắc dưới đây được tổng hợp từ 3 Form CR có bằng chứng thật trên `c01` & `c02` (đã đối chiếu thử trên `team01_c01_gold.xml` và `team01_c02_gold.xml`). Cần giữ trạng thái **Pending** cho tới khi Coach đánh dấu `Approve` trên Google Sheet lớp.*

- **[CR-team01-01 | Pending Coach Approve]:** Quy định rõ phạm vi gán `traffic_light` hướng mặt về camera (gồm đèn bên kia ngã tư có hiệu lực trực tiếp) và tách bbox riêng cho cụm đèn mũi tên nằm trong vỏ độc lập phía dưới/cạnh đèn chính; không nhầm hộp số đếm ngược. *(Ảnh hưởng: ~11 track trên `c01`, `c02`, `c03`; khắc phục `traffic_light F1 = 0.316` trên `c01`.)*
- **[CR-team01-02 | Pending Coach Approve]:** Quy định điều kiện vẽ `lane` tối thiểu (≥ 2 đoạn vạch đứt hoặc 1 đoạn vạch liền nhìn rõ sơn), chuẩn hóa đường tâm `lane` cho vạch đơn/vạch đôi (`double` vẽ trục giữa khe hở 2 vạch để đưa độ lệch từ `5.08 px` xuống `≤ 5 px`), và điều kiện gán `traffic_sign` (chỉ gán mặt trước nhận diện được hình dạng/màu QCVN 41, bỏ qua mặt lưng biển). *(Ảnh hưởng: ~17 track trên `c01`, `c02`, `c09`.)*
- **[CR-team01-03 | Pending Coach Approve]:** Bổ sung bảng tra nhanh 5 nhóm `traffic_sign.category` theo QCVN 41:2019 (phân biệt rõ biển tròn viền đỏ `prohibitory` như `4.75m` P.117, biển tròn nền xanh `mandatory` R.301, biển chữ nhật nền xanh `indication` I.414 và biển phụ `auxiliary`) kèm checklist chống lỗi giữ nguyên mặc định `prohibitory`. *(Ảnh hưởng: ~19 track trên `c02`, `c07`, `c09`; khắc phục `traffic_sign.category kappa = 0.000` dù `F1 = 0.718` trên `c02`.)*
- **[Nội bộ — Không cần CR (Loại A & D)]:** Nhắc quy tắc bật cờ `occluded` (`Q`) thay vì đổi `traffic_light.color` sang `unknown`/`off` khi đèn bị che thoáng qua (khắc phục 1 flicker ở `c01` T5 và 4 flicker ở `c10` T2/T3); bổ sung vùng không gán cho logo YouTube nhỏ góc dưới phải ở clip ban đêm `c09` vào `sources.csv.note`.

## v0 (Khởi tạo — 04/12/2026)

- Khởi tạo Guideline 1 trang cho 5 lớp chính (`lane`, `drivable`, `traffic_light`, `traffic_sign`, `crosswalk`) khớp [cvat_labels_road_v0.json](cvat_labels_road_v0.json), 5 quy tắc video track-based và vùng không gán nhãn cho 10 clip Hà Nội (gồm clip ban đêm `c09`).
