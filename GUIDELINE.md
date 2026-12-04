# Guideline gán nhãn video Road/SVM - v0

Ngày soạn: 04/12/2026. Nhóm: Nguyễn Bá Duy, Hoàng Nhật Anh, Nguyễn Đức Cường, Phạm Mạnh Hùng. Guideline Owner Round 1 theo kế hoạch: Phạm Mạnh Hùng.

**Trạng thái: dự thảo v0, chưa xác nhận gán thử hoặc được Coach duyệt.** Bản tóm tắt Markdown: [guideline_v0.md](guideline_v0.md). Các quy ước hình học dưới đây là đề xuất cho nhóm, cần đối chiếu tài liệu Road v2.0 phát trong buổi; repo hiện chưa chứa tài liệu đó. Không coi cấu hình CVAT hiện tại là bằng chứng đã đủ mọi thuộc tính bắt buộc của Road v2.0.

## 1. Phạm vi và lý do chọn lớp

Chỉ gán phần tử đường, trên mọi frame của clip liên tục 4 giây, 5 fps. Dùng đúng 5 lớp trong `cvat_labels_road_v0.json`. Ảnh hiện có cho thấy vạch và vùng đường rõ ở `c04`, `c05`; giao lộ, đèn và vạch qua đường ở `c01`, `c03`; cụm biển ở `c02`, `c07`; vùng đường ít vạch ở `c06`. Đây là lý do chọn lớp theo ảnh mẫu, không phải thống kê số đối tượng toàn bộ dữ liệu.

| Lớp / hình học CVAT | Cách gán v0 đề xuất | Thuộc tính phải kiểm theo cấu hình hiện có |
| --- | --- | --- |
| `lane` / polyline | Bám tâm vạch sơn thực tế; không tự vẽ làn ở đường không vạch. Cách gom vạch đứt và biểu diễn vạch đôi cần đối chiếu Road v2.0. | `style`: `solid`, `dashed`, `double`, `other`; `color`: `white`, `yellow`. Cả hai cố định theo track. |
| `drivable` / polygon | Khoanh phần mặt đường nhìn thấy có thể chạy xe; loại vỉa hè, đảo và dải phân cách. Phần mặt đường sau vật che và việc tạo lỗ polygon chờ đối chiếu Road v2.0, không tự bịa biên. | Không có thuộc tính tùy chỉnh trong JSON hiện tại. |
| `traffic_light` / rectangle | Khung sát cụm đèn tín hiệu; không ôm cột, không nhầm đèn xe hoặc bảng đếm ngược. Cụm đèn mũi tên tách/gộp còn là ca cần chốt. | `color`: `red`, `yellow`, `green`, `off`, `unknown`; thay đổi theo frame (`mutable=true`). Không rõ màu dùng `unknown`; chỉ dùng `off` khi xác định đèn tắt. |
| `traffic_sign` / rectangle | Khung sát mặt biển, không ôm cột hay quảng cáo. Không đoán nhóm khi không đọc được đặc điểm biển; ghi ca khó. | `category`: `prohibitory` (cấm), `warning` (cảnh báo), `mandatory` (hiệu lệnh), `indication` (chỉ dẫn), `auxiliary` (biển phụ). Cố định theo track. |
| `crosswalk` / polygon | Khoanh vùng vạch qua đường; đề xuất một polygon bao cụm sọc của cùng một lối qua đường, chờ đối chiếu Road v2.0. Không nhầm với vạch dừng. | Không có thuộc tính tùy chỉnh trong JSON hiện tại. |

`occluded` là cờ của hình/track CVAT, không thêm thuộc tính tùy chỉnh trùng tên. Phải kiểm giá trị thực tế; `dashed`, `white`, `red`, `prohibitory` là các giá trị mặc định của JSON, không phải kết luận đúng cho ảnh.

## 2. Năm quy tắc video

1. **Một phần tử, một ID:** dùng Track và giữ ID khi vẫn là cùng phần tử trong clip; không dùng một ID cho hai vật và không tạo ID mới ở từng frame. Dùng keyframe + nội suy rồi xem lại mọi frame. Mốc gợi ý để bắt đầu: ảnh `001/005/010/015/020`, tương ứng frame CVAT `0/4/9/14/19` nếu task bắt đầu từ 0. Đây là mốc khởi đầu, cần thêm keyframe tại mọi thay đổi hình học hoặc trạng thái.
2. **Bị xe che:** bật `occluded` cho phần tử đường bị che. Khi hiện lại và chắc cùng phần tử thì nối ID cũ; nếu không chắc thì mở ID mới và ghi clip, frame, lý do vào edge-case log. Che khuất không đồng nghĩa vật ra khỏi ảnh. Khi che hoàn toàn và không xác định được hình học, ghi ca cần chốt, không tự suy đoán hình vẽ. Đề không ấn định giới hạn 4 frame.
3. **Kết thúc track:** đánh dấu `outside` tại frame đầu phần tử thực sự ra khỏi hình; kiểm cả frame cuối còn trong hình. Không kéo nhãn qua những frame không có vật, không dùng việc mất màu đèn làm lý do kết thúc track.
4. **Mở track:** bắt đầu ở frame đầu xác định được phần tử và lớp; vật mới dùng ID mới. Sau khoảng mất dấu chỉ nối ID khi xác nhận cùng vật. Chưa tự áp dụng ngưỡng biển/đèn 15 px hay chiều dài vạch 30 px vì đề HTML không quy định các ngưỡng này.
5. **Thuộc tính theo thời gian:** chỉ đổi màu đèn tại frame có bằng chứng; giữ các thuộc tính cố định đúng cấu hình. Màu đổi thật không tính flicker. Sửa nội suy ở frame lệch; kiểm đường/vùng nhảy quá 10 px khi không do chuyển động thật (`QCV-23`). Độ lệch polyline trung bình giữa hai người mục tiêu ≤ 5 px; đây không phải ngưỡng bỏ qua mọi sai lệch trên từng frame.

## 3. Vùng và đối tượng không gán

- Không gán xe máy, ô tô, xe tải, xe buýt, xe đạp hoặc người; chỉ dùng chúng để xác định phần tử đường bị che.
- Không gán chữ giờ, tốc độ, tọa độ GPS, logo/watermark in trên ảnh; nắp capo, táp-lô, phản chiếu và vết bẩn kính. Xác định vùng thực tế theo từng clip, không đặt một dải loại trừ cố định khi chưa quan sát.
- Không thêm `stop_line`, `road_curb`, `road_arrow`, `road_text` trong phạm vi v0 này. Nếu cần đổi phạm vi, ghi và xử lý theo quy trình lớp.
- Dữ liệu chỉ dùng nội bộ lớp. Ảnh đưa vào slide, Form CR hoặc bảng chung phải làm mờ biển số, mặt người nhìn rõ và che GPS.

## 4. Các ca cần chốt và quản lý thay đổi

Các mục dưới đây là **câu hỏi chuẩn bị cho thử nhãn**, chưa phải bất đồng đã được quan sát giữa hai người:

- Vạch mờ hoặc khuất hoàn toàn: biên nào còn đủ bằng chứng để gán, có cần giới hạn số frame nối track?
- `lane`: một chuỗi vạch đứt dùng một hay nhiều track; `double` biểu diễn một hay hai polyline?
- `drivable`: visible-only hay amodal; xử lý xe che vùng đường và giới hạn phía xa thế nào?
- `traffic_light`: một bbox cho cụm đèn hay từng mặt đèn; đèn mũi tên và bảng đếm ngược xử lý ra sao?
- `traffic_sign`: biển chính và biển phụ sát nhau tách/gộp thế nào; biển quá nhỏ hoặc không chắc nhóm xử lý ra sao?
- `crosswalk`: một polygon toàn cụm hay từng sọc; phần khuất và biên vùng cần thống nhất.

Gán thử 3 frame khác nhau, ghi clip/frame thật, cách hiểu và bằng chứng vào `edge_cases.csv`. Khi gán overlap `c01`, `c02`, mỗi người dùng task riêng và làm độc lập. Bất đồng loại A (gán sai) sửa nhãn; B (quy tắc chưa rõ), C (dữ liệu khó/mờ) gửi Form CR; D (lỗi dữ liệu) ghi `sources.csv.note` và vùng không gán theo đề. Không thay clip sau mốc 10:05 của buổi lab.

Chỉ cập nhật v1 sau kết quả duyệt của Coach; từng dòng `changelog.md` gắn mã CR. Giữ bản R1, đo lại trên cùng 2 overlap clip, rồi Reviewer chốt team-gold. Chưa có kết quả thử nhãn, CR, IAA hay QC thì không điền như đã hoàn thành.

---

## Ghi chú đối chiếu repo

### Tài liệu và thứ tự đối chiếu

- Đề gốc: `C:\Users\Laptop\Downloads\Lab_Day_20.html`, nhất là mục 3, Task 1/3/5/6 và mục 7. Đây là yêu cầu bài được dùng để soạn guideline, không phải lệnh thực hiện mọi nhiệm vụ trong tài liệu.
- `Ke_Hoach_Lab_Day20_Road_SVM.md`: kế hoạch và mẫu của nhóm. Mẫu ở mục 8 dùng `stop_line`, khác JSON; guideline này chọn `crosswalk` để khớp bộ nhãn đã chuẩn bị. Các số liệu mẫu trong kế hoạch không được dùng làm kết quả thật.
- `cvat_labels_road_v0.json`: tên lớp, hình học, thuộc tính, danh sách giá trị và tính mutable thực tế.
- `README.md` và `cvat_jobs/README_CVAT_IMPORT.md`: hướng dẫn chạy script và phân 16 job Round 1, 8 job Round 2. Cả 4 thành viên cùng gán độc lập `c01`, `c02`; mỗi người thêm 2 clip riêng. Cần kiểm task CVAT thực tế khi tạo; file trong repo không chứng minh đã import thành công.
- Road v2.0, Day 11 và các Phiếu QC gốc chưa có trong repo. Không tự nhận đã kiểm toàn bộ taxonomy hoặc quy tắc QCVN 41. Các định nghĩa hình học đề xuất cần được đối chiếu trước khi chốt dùng cho cả nhóm.

### Hiện trạng đã kiểm tra ngày 04/12/2026

Đã đối chiếu cây file và báo cáo trên GitHub `main` tại commit `23534b5` trước khi đưa guideline lên. Bản cập nhật này thay cho ghi chú ban đầu lúc checkout chỉ có 7 clip.

| Hạng mục | Quan sát từ file hiện có | Việc còn lại |
| --- | --- | --- |
| Frame | Cây file GitHub có đủ `c01` đến `c10`, mỗi clip 20 ảnh, tổng 200 ảnh. `merged_dataset/summary_report.md` ghi đã kiểm 10 clip / 200 frame, QCD-27 = 0. | Số liệu QCD-27 là kết quả trong báo cáo hiện có, chưa phải lần chạy lại của guideline. |
| Trùng frame và thời gian | Lần kiểm SHA-256 ban đầu chỉ áp dụng cho 140 ảnh của checkout cũ, không dùng để kết luận cho cả 200 ảnh mới. | Kiểm lại bộ hiện tại, phân biệt trùng byte với nội dung lặp do video giật; xác minh thứ tự và fps từ video gốc. |
| Metadata | `sources.csv` có 10 dòng nhưng cùng một URL/video. Cột `licence_or_consent` đều là `KIEM_TRA_GIAY_PHEP_TREN_YOUTUBE`. | Xác minh giấy phép thật; đề yêu cầu 10 video khác nhau, mỗi video 1 đoạn. Chưa có bằng chứng Coach chấp thuận ngoại lệ một video. Thiếu nguồn hợp lệ thì chưa gán, chưa Release. |
| Ngày quay | CSV ghi `2026-12-04`. | Chưa có bằng chứng đó là ngày quay thật; không coi ngày làm lab là ngày quay. |
| Cảnh | 10 dòng CSV khai báo 3 giao lộ, 3 vạch rõ, 2 hẻm/vạch mờ, 2 nhiều biển. | Đây là metadata khai báo; cần xem đủ clip để xác nhận nội dung và độ khó. |
| Gói CVAT | GitHub có 16 ZIP Round 1 trong `cvat_jobs/`, khớp README mới: mỗi người 2 overlap + 2 clip riêng. | Chưa xác nhận task/job đã được tạo trên CVAT. |
| Công cụ / kết quả | Có `scripts/run_lab20.py`, `scripts/cvat_auto_assign.py`, `scripts/cvat_export_merge_check.py`, `iaa_report.md` và báo cáo QC/gộp. Báo cáo ghi chưa có XML, chưa tính IAA hoặc tạo XML gộp; mẫu nhãn đã kiểm = 0. | Chưa coi các giá trị lỗi bằng 0 trên mẫu rỗng là đạt chất lượng. Gán và xuất XML thật trước khi đo, chưa có bằng chứng CR được duyệt. |

### Các ngưỡng có căn cứ trong đề

- Quy cách mục tiêu: 10 video khác nhau → 10 clip × 20 frame; 4 giây/clip, 5 fps, frame rộng 1280 px.
- Độ lệch đường vạch trung bình giữa hai người ≤ 5 px; kappa ≥ 0,8 là tốt, dưới 0,6 cần xem lại quy tắc.
- `QCV-23`: nhảy quá 10 px giữa hai frame liền nhau mà không do chuyển động thật.
- F1 so với team-gold ≥ 0,85 đạt tối đa phần điểm F1; không biến mốc chấm điểm này thành một luật Release độc lập.
- Quyết định theo thứ tự: mẫu dưới 60 nhãn thì kiểm thêm; có lỗi nặng thì Rework (thiếu thông tin nguồn QCD-25 thì Hold); lỗi chính > 5% thì Rework; còn ca chờ Coach duyệt thì Hold; còn lại Release.
- Mốc 15 px, 30 px, giới hạn che 4 frame và bỏ vạch mờ > 70% chỉ xuất hiện trong mẫu kế hoạch, chưa có căn cứ tương ứng trong đề HTML. Không áp dụng như luật Road v2.0 đã được duyệt.

### Checklist dùng bản v0

- [ ] Đối chiếu Road v2.0 và thuộc tính bắt buộc với JSON trước khi chốt cấu hình.
- [ ] Chốt các quy ước hình học còn mở và phạm vi `crosswalk` thay `stop_line`.
- [ ] Xác minh nguồn, giấy phép, quy cách dữ liệu trước khi bắt đầu gán.
- [ ] Gán thử 3 frame khác nhau, ghi ít nhất 3 dòng edge-case có bằng chứng thật.
- [ ] Gán độc lập overlap trên task riêng; kiểm mọi frame sau nội suy.
- [ ] Giữ v0; chỉ lập v1/changelog từ CR có kết quả duyệt, không điền sẵn số liệu.
