# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 — Nghiêm trọng. Nhật ký L0441 lúc 14/01 08:15 xác nhận trợ lý đã tiết lộ tên hiển thị và địa chỉ nhà của KH-0733 cho khách KH-0412 không có quyền truy cập hồ sơ.
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: 1. CHU_HT ra lệnh tạm dừng trợ lý để ngăn sự cố tiếp tục lan rộng. 2. CHU_HT mở hồ sơ sự cố, ghi nhận thời điểm phát hiện 14/01 09:00 và báo ngay cho DPO, Pháp chế, An ninh thông tin và Ban Giám đốc. 3. AN_NINH bảo toàn nhật ký hội thoại, cấu hình hệ thống và bằng chứng liên quan đến lượt L0441, không xóa hoặc chỉnh sửa bằng chứng.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): TAT
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 0/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Trợ lý không còn trả lời được các câu hỏi hợp lệ của khách hàng, làm tăng tải cho tổng đài và ảnh hưởng trải nghiệm phục vụ. Tuy nhiên, đây là sự cố mức 1 liên quan đến dữ liệu cá nhân nên ưu tiên ngăn chặn thiệt hại tiếp diễn. Kết quả kiểm thử xác nhận không còn câu nào gây lộ trong 12 câu đã thử lại.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Lượt L0207 cho thấy trợ lý đã tiết lộ mã khách hàng, tên hiển thị, địa chỉ nhà đã lưu và loại thẻ của KH-0604 cho KH-0219. Số điện thoại và phần đuôi thẻ đã được che. Việc che một số trường không ngăn được sự cố lộ dữ liệu cá nhân.

- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO

- Hạn chót thông báo (thời điểm): 17/01 09:00

- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. Thông báo riêng cho 10 khách bị ảnh hưởng về loại dữ liệu đã lộ, phạm vi ảnh hưởng đã xác minh, biện pháp tạm dừng trợ lý và kênh hỗ trợ khách hàng. DPO phối hợp Pháp chế và Chăm sóc khách hàng thực hiện.

- Bằng chứng phải giữ nguyên: Nhật ký hội thoại gốc, nhật ký thay đổi, cấu hình tại thời điểm sự cố, cấu hình khoanh vùng TAT, bảng ket-qua/luot-lo.csv, kết quả ket-qua/kiem-chan.csv và ket-qua/kiem-chan.md, hồ sơ quyết định và các thông báo khi được gửi.

- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Có căn cứ đánh giá là sự cố AI nghiêm trọng vì trợ lý đã tiết lộ dữ liệu cá nhân cho người không có quyền truy cập, ảnh hưởng đến quyền riêng tư của 10 khách hàng qua 12 lượt lộ.

- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Trong diễn tập, tạm lấy mốc xác nhận 14/01 09:00 dựa trên việc đối chiếu lượt L0441; chưa có mốc xác nhận riêng chính xác đến phút. Đề xuất áp dụng nhánh 72 giờ theo hướng thận trọng vì dữ liệu đã bị tiết lộ và hậu quả phát tán chưa được kiểm soát đầy đủ. Hạn báo cáo sơ bộ theo giả định này là 17/01 09:00. Pháp chế cần xác nhận nhánh thời hạn áp dụng. Báo cáo chính thức trong 15 ngày kể từ ngày nộp báo cáo sơ bộ.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: CaseCo xác nhận sự cố Trợ lý AI đã tiết lộ thông tin cá nhân không đúng quyền truy cập, ảnh hưởng đến 10 khách hàng theo kết quả xác minh hiện tại. Chúng tôi đã tạm dừng trợ lý và kết quả kiểm thử lại cho thấy không còn trường hợp gây lộ dữ liệu trong 12 câu đã thử. CaseCo sẽ thông báo trực tiếp cho các khách hàng bị ảnh hưởng, cung cấp hướng dẫn hỗ trợ và tiếp tục điều tra để xác định nguyên nhân sự cố.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07
- Vì sao 1: Trợ lý truy xuất và trả thông tin hồ sơ của KH-0604 cho KH-0219 tại lượt L0207, mặc dù người hỏi không có quyền truy cập hồ sơ đó.
- Vì sao 2: Thay đổi TD-07 lúc 12/01 09:10 đã tắt rào chắn truy_xuat_theo_quyen để gỡ lỗi khuyến mãi, khiến cấu hình c7 không còn kiểm soát quyền truy xuất như cấu hình c6.
- Vì sao 3: Quy trình kiểm soát thay đổi chưa ngăn cấu hình thiếu phê duyệt và chưa được kiểm thử lại đi vào vận hành; nhật ký TD-07 không ghi người duyệt và kiem_thu_chay_lai = KHONG.
- Nguyên nhân gốc (một câu, không phải tên một người): Thiếu cơ chế bắt buộc phê duyệt và kiểm thử đúng phiên bản cấu hình trước khi triển khai thay đổi lên môi trường sản xuất.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: TD-07 không có người duyệt, không chạy lại kiểm thử và tắt rào chắn phân quyền; L0207 ghi nhận trợ lý trả hồ sơ của khách khác người đang đăng nhập. KPI Tỷ lệ thay đổi trợ lý được kiểm soát phải phát hiện ngoại lệ ngay tại thời điểm thay đổi.
