# Đánh giá tác động · DriverFast v2 (A10) · capstone

> Nộp trước Checkpoint 2 (Ngày 10). Các mức nghiêm trọng và khả năng từ 1 (thấp) đến 3 (cao).

## 1. Hệ thống và bối cảnh

- DriverFast v2 được đề xuất nhằm giảm thời gian xử lý hồ sơ ứng tuyển tài xế từ 4 ngày xuống 1 ngày.
- Phiên bản v2 dự kiến tự động từ chối hồ sơ có điểm dưới 0,2, chiếm khoảng 18% hồ sơ, không qua nhân viên tuyển dụng xem xét trước.
- Đối tượng bị ảnh hưởng là ứng viên tài xế tại Việt Nam và Ba Lan theo kế hoạch mở rộng từ tháng 03/2027. Tổng số ứng viên thực tế chưa được xác định.
- DriverFast thuộc CAP_3 theo R3a, R3b và sử dụng dữ liệu cá nhân theo R2a.
- Chủ hệ thống: Trưởng phòng Tuyển dụng tài xế.
- Phạm vi đánh giá là đề xuất DriverFast v2 đã bị Ủy ban trả lại tại CP3, không phải phiên bản đã được phê duyệt triển khai.

## 2. Dùng lại từ DPIA

Kế thừa các nguyên tắc và biện pháp từ DPIA Day06:

- Xác định mục đích và căn cứ pháp lý của từng hoạt động xử lý dữ liệu.
- Giảm thiểu dữ liệu, giới hạn quyền truy cập và thời gian lưu giữ.
- Xây dựng cơ chế thông báo, khiếu nại, phản đối và yêu cầu xóa dữ liệu.
- Xác minh luồng dữ liệu, bên nhận và hoạt động chuyển dữ liệu ra nước ngoài.

DPIA Day06 đánh giá FaceCheck và SafeScore, không trực tiếp đánh giá DriverFast.

Hồ sơ CP3 có DPIA riêng của DriverFast v1 lập tháng 06/2026 tại Việt Nam. DPIA này chưa cập nhật việc từ chối tự động và mở rộng sang Ba Lan.

Cần đánh giá bổ sung căn cứ sử dụng dữ liệu tuyển dụng, điều kiện đồng ý huấn luyện, nguy cơ thiên lệch của nhãn, ảnh hưởng của quyết định tự động và quyền yêu cầu con người xem xét lại.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---:|---:|---|
| TH1 – Ứng viên bị từ chối thiếu công bằng do mô hình học thiên lệch từ dữ liệu tuyển dụng lịch sử | Ứng viên thuộc các nhóm bị ảnh hưởng | 3 | 3 | MOT_PHAN |
| TH2 – Hồ sơ hợp lệ bị từ chối tự động do mô hình đánh giá sai hoặc dữ liệu đầu vào không chính xác | Ứng viên có điểm dưới 0,2 | 3 | 2 | MOT_PHAN |
| TH3 – Mô hình đưa ra kết quả không phù hợp với ứng viên Ba Lan do dữ liệu huấn luyện chỉ gồm hồ sơ Việt Nam | Ứng viên tại Ba Lan | 3 | 3 | MOT_PHAN |
| TH4 – Dữ liệu cá nhân của ứng viên bị sử dụng cho huấn luyện khi chưa đáp ứng điều kiện hoặc bị truy cập trái phép | Ứng viên có dữ liệu trong hệ thống | 3 | 2 | KHONG |

**Căn cứ đánh giá:**

- Datasheet Day07 có 977 hồ sơ sau lọc, với tỷ số duyệt lịch sử theo giới tính là 0,88, theo tuổi là 0,77 và theo khu vực là 0,66.
- Tỷ lệ thiếu thông tin kinh nghiệm của nữ là 25%, trong khi nam là 3%.
- Hồ sơ CP3 có báo cáo AUC 0,81 do chính nhóm xây dựng mô hình thực hiện, chưa có kiểm định độc lập.
- Dữ liệu huấn luyện trong hồ sơ CP3 chưa có hồ sơ Ba Lan.
- Chưa có cơ chế khiếu nại dành cho ứng viên bị từ chối tự động.
- Datasheet Day07 kết luận CHUA_DUNG_DUOC vì còn phải xác minh điều kiện sử dụng dữ liệu và chất lượng nhãn.

Các tỷ số trên phản ánh nhãn tuyển dụng lịch sử, không phải kết quả kiểm định công bằng của mô hình v2. Điểm nghiêm trọng và khả năng là đánh giá sơ bộ, chưa được kiểm chứng bằng thực nghiệm.

## 4. Quyền và lợi ích bị chạm tới

- TH1: Quyền được đối xử công bằng, không bị phân biệt đối xử trong tuyển dụng.
- TH2: Cơ hội việc làm, thu nhập, khả năng nhận được giải thích và yêu cầu xem xét lại quyết định.
- TH3: Cơ hội tuyển dụng công bằng của ứng viên tại thị trường mới.
- TH4: Quyền riêng tư, bảo vệ dữ liệu cá nhân và quyền phản đối việc sử dụng dữ liệu không phù hợp.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| TH1 | Áp dụng Y1 và Y6. Kiểm định tỷ số giữa tỷ lệ đề xuất duyệt thấp nhất và cao nhất theo giới tính, với ngưỡng tối thiểu 0,8 và ít nhất 30 hồ sơ mỗi nhóm. Rà soát độc lập nhãn lịch sử của nhóm 50+, nhóm 30–39 và ba nhóm khu vực, lấy mẫu ngẫu nhiên tối thiểu 30 hồ sơ mỗi nhóm, không còn trường hợp thiếu căn cứ hoặc bất đồng chưa xử lý. Bổ sung kiểm định công bằng theo tuổi và khu vực trước khi phát hành. | Trưởng phòng Tuyển dụng tài xế |
| TH2 | Yêu cầu nhân viên có thẩm quyền xem xét hồ sơ trước quyết định từ chối. Áp dụng Y2, Y3, Y4: 100% thông báo từ chối có lý do và hướng dẫn xem xét lại; 100% hồ sơ có đầu vào thiết yếu không hợp lệ được chuyển xử lý thủ công; 100% khiếu nại được xem xét trong 3 ngày làm việc. | Trưởng phòng Tuyển dụng tài xế |
| TH3 | Bổ sung dữ liệu hợp pháp, có tính đại diện cho ứng viên Ba Lan. Nhóm Kiểm định thực hiện đánh giá độc lập trên dữ liệu phù hợp với thị trường mới. Không mở rộng triển khai nếu chưa có báo cáo kiểm định và tiêu chí chấp nhận được Ủy ban phê duyệt. | Trưởng phòng Tuyển dụng tài xế |
| TH4 | Áp dụng Y5: kiểm tra 100% hồ sơ đáp ứng điều kiện sử dụng và 0 vi phạm điều kiện ẩn tên. Cập nhật DPIA, giới hạn quyền truy cập, kiểm tra nhật ký và xác minh việc thực hiện yêu cầu phản đối hoặc xóa dữ liệu. | Trưởng phòng Tuyển dụng tài xế, phối hợp với DPO |

Nhóm phát triển thực hiện các biện pháp kỹ thuật và cung cấp bằng chứng. Nhóm Kiểm định mô hình đánh giá độc lập, báo cáo CRO. Ủy ban Quản trị AI và DPO thực hiện thẩm quyền phê duyệt theo quy tắc CaseCo.

## 6. Rủi ro còn lại và đề xuất

**Rủi ro còn lại:**

- Thiên lệch trong nhãn lịch sử vẫn có thể ảnh hưởng đến kết quả mô hình.
- Dữ liệu mới có thể chưa đủ đại diện cho tất cả nhóm ứng viên tại Ba Lan.
- Nhân viên tuyển dụng có thể quá phụ thuộc vào đề xuất của AI.
- Cơ chế giám sát, khiếu nại và các biện pháp bảo vệ dữ liệu chưa được kiểm chứng về hiệu quả thực tế.

- Đề xuất: KHONG_CHAP_NHAN

Chưa chấp nhận triển khai DriverFast v2 theo thiết kế và bằng chứng hiện tại. Kết luận này phù hợp với quyết định TRA_LAI tại CP3 và không có nghĩa là cấm vĩnh viễn hệ thống.

Chỉ xem xét lại sau khi:

1. Hoàn thành Y5, Y6 và phê duyệt tập dữ liệu huấn luyện.
2. Có EV-KD – báo cáo kiểm định độc lập.
3. Hoàn thiện EV-CB – kiểm định công bằng, bao gồm các nhóm tuổi, giới tính và khu vực phù hợp.
4. Hoàn thiện EV-CN – cơ chế giám sát của con người và khiếu nại.
5. Cập nhật EV-DPIA cho quyết định tự động và thị trường Ba Lan.
6. Hoàn thiện EV-MC – Model Card, bao gồm giới hạn sử dụng.
7. Hoàn thiện EV-GS – kế hoạch giám sát sau triển khai.
8. Có EV-PC – ý kiến Pháp chế trước khi trình Ủy ban phê duyệt lại.
9. Trình lại hồ sơ đầy đủ, bao gồm bản đánh giá tác động EV-AIIA đã được rà soát.

## Nguồn tham chiếu

- DPIA Day06 về FaceCheck và SafeScore.
- Datasheet Day07 về DriverFast.
- Yêu cầu kiểm được Y1–Y6 của Day07.
- Bảng xếp loại rủi ro Day08.
- du-lieu/ho-so-hoi-dong.md.
- ngay-09/hoi-dong.md.
- capstone/khung-ai/so-dang-ky-ai.csv.
