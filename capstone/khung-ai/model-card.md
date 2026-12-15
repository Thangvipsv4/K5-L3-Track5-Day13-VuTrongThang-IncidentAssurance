# Model card · DriverFast v2

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2, kiểm định ngày 11/12/2026.
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Hồi quy logistic dùng điểm bài thi và số vi phạm. Ngưỡng duyệt chung 0.50.

## 2. Mục đích sử dụng

- Dùng cho: kiểm định ngoại tuyến đề xuất hỗ trợ xét hồ sơ tài xế.
- Không được dùng cho: tự động từ chối, quyết định nhân sự khác hoặc triển khai sang thị trường mới.

## 3. Nhóm người được đánh giá

Ứng viên tài xế trong bộ dữ liệu giả lập. Kiểm tra theo giới, tuổi và khu vực, kể cả giao thoa giới × khu vực.

## 4. Chỉ số

Độ khớp nhãn tuyển dụng cũ 0.690. Ngưỡng DI ≥ 0.80 theo từng chiều. Theo dõi thêm DP, EO, EOdds và PP.

## 5. Dữ liệu đánh giá

977 hồ sơ giả lập, dự đoán ngoài mẫu theo năm phần có sẵn. Mỗi hồ sơ được đánh giá bằng mô hình học từ bốn phần còn lại. Thiếu tập kiểm tra độc lập theo thời gian và thị trường.

## 6. Dữ liệu huấn luyện

Mỗi lượt huấn luyện dùng quyết định lịch sử làm nhãn. Bản giải thích cuối học lại từ cả 977 hồ sơ. Loại dữ liệu kinh nghiệm vì việc bỏ trống có thể khác theo giới.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---:|---:|---:|---|
| Nam | 855 | 0.55 | 0.73 | Đánh giá ngoài phần huấn luyện |
| Nữ | 122 | 0.55 | 0.71 | Đánh giá ngoài phần huấn luyện |
| 50 trở lên (nhóm nhỏ) | 40 | 0.62 | 0.88 | Mẫu nhỏ |
| dưới 50 | 937 | 0.54 | 0.72 | Đánh giá ngoài phần huấn luyện |
| NGOAI_THANH | 358 | 0.55 | 0.72 | Đánh giá ngoài phần huấn luyện |
| NOI_THANH | 427 | 0.54 | 0.70 | Đánh giá ngoài phần huấn luyện |
| TINH_LAN_CAN | 192 | 0.56 | 0.81 | Đánh giá ngoài phần huấn luyện |

## 8. Cân nhắc đạo đức

DI giới 1.00, tuổi 0.87, khu vực 0.96. Nữ nội thành có impact ratio 0.75 với khoảng [0.51, 1.11]. Nhãn lịch sử có thể chứa thiên lệch tuyển dụng.

## 9. Khuyến cáo và giới hạn

Đề xuất TRA_LAI. Yêu cầu nhãn lái thử, kiểm tra dữ liệu thiếu và đánh giá lại nhóm nhỏ. Trưởng phòng bố trí người có quyền sửa quyết định và tiếp nhận khiếu nại. Theo hồ sơ kế thừa, A10 thuộc CAP_3, EU CAO và Việt Nam THAP trong bối cảnh đã phân loại. Ủy ban và DPO phải xét lại trước triển khai.

## 10. Tóm tắt cho ứng viên

Công cụ thử nghiệm xem xét bài thi lái xe và lịch sử vi phạm. Nếu thông tin của bạn thiếu hoặc sai, bạn có thể gửi bằng chứng cho bộ phận tuyển dụng và yêu cầu một nhân viên xem xét lại.

