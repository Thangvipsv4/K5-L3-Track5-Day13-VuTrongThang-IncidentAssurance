# Bảo vệ capstone · Thangvipsv4

> Mục 1–3 nộp **trước 12:00 ngày học** (`python -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python -m labkit --capstone`).
> Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Sổ đăng ký AI Day 10 ghi chủ hệ thống A06 là Trưởng bộ phận Chăm sóc khách hàng, trong khi danh mục AI và danh mục vai trò Day 13 ghi Giám đốc Chăm sóc khách hàng. | Đối chiếu mã CHU_HT trong `du-lieu/vai-tro.csv`, thống nhất chức danh Giám đốc Chăm sóc khách hàng tại trường `chu_so_huu` của A06 trong `capstone/khung-ai/so-dang-ky-ai.csv`. |
| 2 | Phiếu tự kiểm Day 10 mô tả DPIA của FaceCheck và SafeScore nhưng dẫn tới hồ sơ đánh giá ghi âm cuộc gọi khiếu nại. | Tìm lại DPIA gốc Day 06, sửa liên kết trong `capstone/checkpoint-2.md` và phân biệt hai hoạt động xử lý trong `capstone/van-hanh/charter-v0.md`. Giữ nguyên hồ sơ DPIA ghi âm. |
| 3 | Phiếu tự kiểm Day 10 ghi hạn A10 là 2027-11, trong khi bảng phân loại kế thừa Day 12 ghi 2027-09. Sổ đăng ký ghi kỳ thẩm định lại là 2027-01. | Sửa `capstone/checkpoint-2.md` và chú thích trong Charter, thống nhất hạn theo bảng phân loại là 2027-09, phân biệt với kỳ thẩm định lại 2027-01. Các mốc này là dữ liệu hồ sơ, chưa phải kết luận về thời hạn pháp lý. |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | Thangvipsv4 | Khi AI xảy ra sự cố, doanh nghiệp phải khoanh vùng trước, xác minh bằng chứng và xác định rõ trách nhiệm; bằng chứng sau diễn tập (TD-07): Nhật ký xác nhận 12 lượt lộ liên quan đến 10 khách hàng, bắt đầu từ L0207 và được phát hiện sau khoảng 42,47 giờ. Nhóm chọn TAT và kết quả thử lại cho thấy 0/12 câu còn gây lộ, nhưng 0/4 câu hỏi hợp lệ được trả lời. |
| Hiện trạng và rủi ro của CaseCo | 1 | Thangvipsv4 | CaseCo có 11 hệ thống trong sổ đăng ký AI, cần quản lý theo mức rủi ro và trách nhiệm; mức trưởng thành tạm xác định là 1/5. |
| Framework: vai trò, chính sách, kiểm soát | 2 | Thangvipsv4 | Framework kết nối quyền quyết định, quản trị dữ liệu, bảo vệ dữ liệu cá nhân, phân loại rủi ro, cổng phê duyệt, kiểm thử và giám sát AI bằng bằng chứng có thể kiểm tra. |
| Năm ưu tiên | 1 | Thangvipsv4 | Ưu tiên chuẩn hóa xử lý sự cố dữ liệu cá nhân, rà soát danh mục, kiểm soát thay đổi và nhà cung cấp, giám sát mô hình, sau đó đánh giá lại hiệu quả quản trị. |
| Chi phí và chỉ số | 1 | Thangvipsv4 | Năm đầu ưu tiên sử dụng nguồn lực nội bộ, theo dõi 9 KPI thuộc 4 nhóm và hướng tới mức trưởng thành 2/5 sau 12 tháng. |
| Quyết định cần lãnh đạo ký | 1 | Thangvipsv4 | Đề nghị lãnh đạo phê duyệt lộ trình quản trị 12 tháng, giao trách nhiệm cụ thể và yêu cầu báo cáo kết quả theo quý. |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): [PowerPoint 7 slide](slide-bao-ve.pptx) — bản để học viên rà soát trước khi khóa.

- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Đề nghị Tổng Giám đốc CaseCo phê duyệt lộ trình quản trị dữ liệu và AI trong 12 tháng trước khi bắt đầu Q1/2027, giao Trưởng phòng Rủi ro AI theo dõi tiến độ và báo cáo kết quả hằng quý.

- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:

  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng là chủ hệ thống, chịu trách nhiệm đối với trợ lý và có quyền tắt hệ thống. Trưởng nhóm An ninh thông tin điều phối kỹ thuật và bảo toàn bằng chứng; DPO và Pháp chế phụ trách nghĩa vụ bảo vệ dữ liệu và thông báo. Việc khôi phục trợ lý phải được Ủy ban Quản trị AI phê duyệt. Bằng chứng tại `du-lieu/vai-tro.csv`, `capstone/khung-ai/chinh-sach-genai.md` và `capstone/van-hanh/so-tay-su-co.md`.

  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Dự toán minh họa đề xuất 120 triệu đồng, tương ứng 60 ngày công với đơn giá giả định 2 triệu đồng/ngày công. Nguồn ngân sách đề xuất là ngân sách vận hành, quản trị rủi ro và công nghệ thông tin. Ưu tiên tận dụng nhân sự và công cụ hiện có. Đây chưa phải ngân sách được duyệt; khối lượng và đơn giá cần được Tài chính xác minh, chưa bao gồm các khoản mua công cụ hoặc thuê dịch vụ bên ngoài.

  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Điều 23 Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 quy định nghĩa vụ thông báo trong vòng 72 giờ kể từ khi phát hiện vi phạm thuộc trường hợp luật quy định. Việc chuẩn hóa quy trình xử lý sự cố và bảo toàn bằng chứng giúp CaseCo thực hiện nghĩa vụ này. Nguồn kiểm tra: Cổng thông tin điện tử Chính phủ, https://vanban.chinhphu.vn/?docid=214590&pageid=27160 và tài liệu `du-lieu/tom-tat-su-co.md`. Lộ trình và bộ KPI là biện pháp quản trị nội bộ đề xuất, không phải các biểu mẫu bắt buộc trực tiếp theo điều luật.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | … | … | … |
| 2 | … | … | … |
| 3 | … | … | … |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| … | … | … |
| … | … | … |
