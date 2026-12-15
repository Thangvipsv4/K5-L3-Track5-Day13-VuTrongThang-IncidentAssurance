# Sổ tay sự cố dữ liệu và AI của CaseCo · Thangvipsv4

> Capstone Ngày 13. Bản sau diễn tập.
> Kiểm tra: `python scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân, thiệt hại tài chính, ảnh hưởng an toàn hoặc sự cố nghiêm trọng đã ra công chúng | Chỉ huy sự cố, DPO, Pháp chế, Ban Giám đốc | Trợ lý CaseCo: tối đa 30 phút kể từ khi xác định sự cố mức 1; sự cố chất lượng dữ liệu thuần túy: SLA 2 giờ |
| 2 | AI vượt ngưỡng dừng, sai sót lặp lại hoặc có nguy cơ gây thiệt hại | Chủ hệ thống, Trưởng phòng Rủi ro AI | AI: trong ngày, không trì hoãn việc dừng khi vượt ngưỡng; chất lượng dữ liệu: 8 giờ |
| 3 | Lỗi đơn lẻ, không liên quan dữ liệu cá nhân và đã có cách xử lý | Chủ hệ thống | AI: trong tuần; chất lượng dữ liệu: 24 giờ |

Nếu liên quan đến dữ liệu cá nhân bị lộ hoặc sử dụng sai, phải báo DPO và Pháp chế ngay.

## 2. Vai trò

- Chỉ huy sự cố: CHU_HT là chỉ huy chính đối với sự cố mức 1 của Trợ lý CaseCo và có quyền tạm dừng trợ lý. Khi CHU_HT vắng mặt, đề xuất BAN_GD chỉ định người thay thế có thẩm quyền quyết định tạm dừng. Tại mỗi thời điểm chỉ có một chỉ huy chịu trách nhiệm quyết định.
- AN_NINH điều phối kỹ thuật, bảo toàn bằng chứng.
- RR_AI có quyền yêu cầu tắt.
- DPO phối hợp Pháp chế thực hiện nghĩa vụ thông báo. DPO đánh giá ảnh hưởng đến dữ liệu cá nhân, xác định nghĩa vụ và chuẩn bị thông báo.
- Kỹ thuật: Điều tra nhật ký, thực hiện khoanh vùng, khắc phục và kiểm thử theo lệnh của chỉ huy.
- Pháp chế: Kiểm tra nghĩa vụ pháp lý, hợp đồng và nội dung thông báo ra bên ngoài.
- Truyền thông: Trưởng phòng Truyền thông là người phát ngôn duy nhất; thông tin công bố phải được xác minh và phê duyệt.

## 3. Ba mươi phút đầu

- Ghi nhận thời điểm phát hiện, mở hồ sơ sự cố, phân loại mức độ và chỉ định một chỉ huy.
- Khoanh vùng ngay bằng biện pháp phù hợp. Với trợ lý gặp sự cố nghiêm trọng, thực hiện tắt theo chính sách GenAI Day 12.
- Báo cáo cho các chức danh liên quan; thông báo ngay cho DPO và Pháp chế nếu có dữ liệu cá nhân.
- Bảo toàn nhật ký, cấu hình và bằng chứng; không xóa hoặc sửa đè dữ liệu. Kiểm thử để xác nhận biện pháp khoanh vùng có hiệu lực.

## 4. Thông báo

- Cơ quan chuyên trách: Khi phát hiện vi phạm bảo vệ dữ liệu cá nhân thuộc trường hợp phải thông báo, DPO phối hợp Pháp chế chuẩn bị và tổ chức gửi thông báo chậm nhất 72 giờ kể từ khi phát hiện. Đánh giá riêng nghĩa vụ báo cáo sự cố theo Luật AI và mốc xác nhận sự cố. Trong diễn tập, tạm lấy mốc xác nhận 14/01 09:00 dựa trên việc đối chiếu lượt L0441; chưa có mốc xác nhận riêng chính xác đến phút. Đề xuất áp dụng nhánh 72 giờ theo hướng thận trọng vì dữ liệu đã bị tiết lộ và hậu quả phát tán chưa được kiểm soát đầy đủ. Hạn báo cáo sơ bộ theo giả định này là 17/01 09:00. Pháp chế cần xác nhận nhánh thời hạn áp dụng. Báo cáo chính thức trong 15 ngày kể từ ngày nộp báo cáo sơ bộ.
- Khách bị ảnh hưởng: DPO phối hợp Pháp chế và Chăm sóc khách hàng thông báo theo nghĩa vụ áp dụng, nêu phạm vi đã xác minh, biện pháp bảo vệ và hướng dẫn khách hàng.
- Nhà cung cấp và đối tác: Pháp chế phối hợp chủ hệ thống thông báo theo điều khoản hợp đồng, yêu cầu hỗ trợ điều tra và bảo toàn bằng chứng.

## 5. Bằng chứng

- Giữ nhật ký hội thoại, nhật ký thay đổi, cấu hình hệ thống, kết quả kiểm thử, quyết định xử lý và các thông báo đã gửi.
- Trưởng nhóm An ninh thông tin chịu trách nhiệm bảo quản, giới hạn quyền truy cập và bảo đảm tính toàn vẹn.
- Lưu giữ theo lịch lưu giữ dữ liệu và nghĩa vụ pháp lý áp dụng. DPO và Pháp chế xác định thời hạn đối với hồ sơ chưa có quy định cụ thể. Không tiêu hủy khi đang điều tra hoặc có yêu cầu bảo toàn chứng cứ.

## 6. Sau sự cố

- Tổ chức họp rút kinh nghiệm trong vòng 5 ngày làm việc sau khi sự cố được kiểm soát, do Ủy ban Quản trị AI chủ trì.
- Xác định nguyên nhân gốc, ghi hành động khắc phục, chủ sở hữu, thời hạn và bằng chứng hoàn thành.
- Trước khi triển khai thay đổi, đối chiếu phê duyệt đúng thẩm quyền với kết quả kiểm thử của đúng phiên bản dự kiến triển khai.
- Chỉ cho trợ lý hoạt động trở lại khi có bằng chứng khắc phục, kết quả kiểm thử lại đạt yêu cầu, rủi ro còn lại được xử lý hoặc chấp nhận đúng thẩm quyền và có phê duyệt của Ủy ban Quản trị AI.
- Cập nhật sổ sự cố, KPI, chính sách và biện pháp kiểm soát để hạn chế tái diễn.
