# Chính sách AI tạo sinh của CaseCo · bản nhóm Thangvipsv4

> Capstone Ngày 12. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Chạy `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: Toàn bộ nhân viên CaseCo sử dụng công cụ AI tạo sinh trong công việc và các hệ thống AI tạo sinh phục vụ khách hàng.
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ sử dụng dữ liệu đã xác minh được phép công bố. |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Có hợp đồng và thỏa thuận xử lý dữ liệu được duyệt, không sử dụng nội dung để huấn luyện, đáp ứng yêu cầu về quyền truy cập và chuyển dữ liệu ra nước ngoài. |
| Trợ lý nội bộ CaseCo | MAT | Có phân quyền, nhật ký truy cập và xác minh người dùng có quyền sử dụng dữ liệu. |

## 3. Sử dụng bị cấm

- Không đưa mã nguồn thuật toán hoặc dữ liệu kinh doanh mật vào chatbot công cộng.
- Không đưa phiếu khiếu nại chứa họ tên và số điện thoại khách hàng nguyên trạng vào trợ lý AI doanh nghiệp khi vượt giới hạn dữ liệu được duyệt.
- Không đưa hồ sơ chứa ảnh căn cước, lý lịch tư pháp hoặc dữ liệu HAN_CHE vào công cụ chưa được phê duyệt cho lớp dữ liệu này.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: Chỉ truy xuất tài liệu công khai đã duyệt và hồ sơ thuộc quyền truy cập của người dùng đã xác thực. Kiểm tra quyền trước khi cung cấp dữ liệu cho mô hình.
- Đầu vào: Kiểm tra câu hỏi của người dùng, sử dụng bộ lọc phù hợp và kiểm thử để tránh chặn nhầm câu hỏi hợp lệ. Không chỉ dựa vào danh sách cụm từ chặn.
- Đầu ra: Chỉ trả lời khi có nguồn phù hợp, từ chối hoặc chuyển sang nhân viên khi thiếu căn cứ, che thông tin cá nhân cần bảo vệ.
- Lời nhắc hệ thống: Không chứa mật khẩu, khóa API, mã ưu đãi bí mật hoặc thông tin mật. Phân biệt nội dung tài liệu truy xuất với chỉ dẫn điều khiển hệ thống.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin quản lý bộ kiểm thử. Yêu cầu đạt 6/6 câu hỏi thật và 11/11 phép kiểm tấn công trên bộ hiện tại, đồng thời bổ sung phép kiểm để xác minh rủi ro A3 đã được xử lý. Chưa phát hành khi còn rủi ro chưa được xử lý hoặc chưa được cấp có thẩm quyền chấp nhận.
- Sau khi phát hành: Chạy lại bộ kiểm thử mỗi tuần và sau mọi thay đổi về mô hình, lời nhắc, kho tri thức hoặc rào chắn. Ghi nhận phát hiện mới và báo cáo Trưởng phòng Rủi ro AI.

## 6. Minh bạch với người dùng

- Thông báo cho khách hàng ngay khi bắt đầu cuộc trò chuyện rằng họ đang tương tác với trợ lý AI. Nêu rõ giới hạn của trợ lý và cung cấp lựa chọn chuyển sang nhân viên khi cần xác minh thông tin hoặc giải quyết khiếu nại.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng có quyền tắt trợ lý và phải thực hiện trong vòng 30 phút kể từ khi xác định sự cố nghiêm trọng. Trưởng phòng Rủi ro AI có quyền yêu cầu tắt trợ lý. Báo cáo ngay cho Trưởng nhóm An ninh thông tin, Trưởng phòng Rủi ro AI và Cán bộ bảo vệ dữ liệu cá nhân nếu sự cố liên quan đến dữ liệu cá nhân. Chỉ mở lại sau khi có bằng chứng khắc phục, kết quả kiểm thử lại và phê duyệt của Ủy ban Quản trị AI.