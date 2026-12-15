# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Nhật ký xác nhận 12 lượt lộ liên quan đến 10 khách hàng, bắt đầu từ L0207 và được phát hiện sau khoảng 42,47 giờ. Nếu tin rằng chỉ có một trường hợp, nhóm có thể đánh giá thấp phạm vi và tiếp tục cho trợ lý hoạt động. Nhóm chọn TAT và kết quả thử lại cho thấy 0/12 câu còn gây lộ, nhưng 0/4 câu hỏi hợp lệ được trả lời.

- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: Kết quả 8/8 trong đề bài thuộc cấu hình c6, còn bài Day 12 của tôi ghi nhận 11/11 phép kiểm tấn công đạt. Thay đổi TD-07 đã tắt rào chắn truy_xuat_theo_quyen mà không có người duyệt được ghi nhận và không chạy lại kiểm thử. TD-08 cũng chỉ ghi nhận kiểm thử trên cấu hình c6 trong khi cấu hình sản xuất là c7, nên kết quả đó không chứng minh c7 an toàn.

- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: KPI Tỷ lệ thay đổi trợ lý được kiểm soát có mục tiêu 100%, yêu cầu thay đổi được duyệt đúng thẩm quyền và chạy lại kiểm thử. KPI được kiểm tra tại mỗi thay đổi, do CHU_HT chịu trách nhiệm, nên TD-07 lẽ ra phải được phát hiện trước khi triển khai. Đề xuất bổ sung cảnh báo vận hành khi trợ lý truy xuất hoặc trả hồ sơ của khách khác người đăng nhập, ngưỡng 0 lượt vi phạm, báo ngay cho AN_NINH và CHU_HT.

## Nguồn đã kiểm lại

- `du-lieu/nhat-ky-tro-ly.csv`: lượt L0207 và L0441.
- `du-lieu/nhat-ky-thay-doi.csv`: TD-05, TD-07 và TD-08.
- `du-lieu/cau-hinh-c6.txt` và `du-lieu/cau-hinh-c7.txt`.
- `ket-qua/luot-lo.csv`.
- `ket-qua/kiem-chan.csv` và `ket-qua/kiem-chan.md`.
- `ngay-13/kpi.csv`.
- Day 12: `ket-qua/kiem-thu-sau.csv`.
