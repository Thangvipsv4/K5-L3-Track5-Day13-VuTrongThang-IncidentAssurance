# Chính sách AI của CaseCo · bản phác thảo

> Bản phác thảo Day09. Các phân công, nhịp rà soát và thời hạn mới trong chính sách này là phương án quản trị đề xuất. Xem [khung chính sách](../../du-lieu/khung-chinh-sach-ai.md).

## 1. Mục đích và phạm vi

- Quản lý rủi ro trong toàn bộ vòng đời hệ thống AI, bảo đảm an toàn, công bằng, bảo mật và trách nhiệm giải trình.
- Áp dụng cho toàn bộ hệ thống AI do CaseCo tự phát triển, mua từ nhà cung cấp hoặc do nhân viên sử dụng trong công việc, bao gồm Shadow AI.

## 2. Nguyên tắc

- Mỗi hệ thống AI phải có chủ sở hữu nghiệp vụ và mục đích sử dụng rõ ràng.
- Chỉ sử dụng dữ liệu phù hợp với mục đích và có căn cứ pháp lý.
- Kiểm định chất lượng, công bằng và an toàn theo mức độ rủi ro.
- Bảo đảm tính minh bạch, khả năng giám sát của con người và cơ chế khiếu nại.
- Không triển khai hệ thống khi chưa đáp ứng các điều kiện phê duyệt tương ứng.

## 3. Vai trò

- Tuyến 1: Chủ hệ thống và nhóm phát triển chịu trách nhiệm về nghiệp vụ, kỹ thuật và rủi ro phát sinh.
- Tuyến 2: Phòng Rủi ro AI, Nhóm Kiểm định mô hình và DPO thực hiện giám sát, kiểm định và phản biện độc lập với nhóm phát triển.
- Tuyến 3: Kiểm toán nội bộ đánh giá hoạt động của tuyến 1 và tuyến 2, báo cáo cho Ủy ban Kiểm toán.
- Hội đồng quản trị thực hiện trách nhiệm giám sát cuối cùng.
- Nhóm Kiểm định báo cáo cho CRO, không báo cáo cho CTO và không có quyền tự phê duyệt mô hình.

## 4. Phân cấp rủi ro

- CAM: Từ chối đề xuất thuộc các hành vi bị cấm.
- CAP_3: Hệ thống rủi ro cao, áp dụng R3a, R3b hoặc R3c.
- CAP_2: Hệ thống không thuộc CAP_3 nhưng đáp ứng R2a, R2b hoặc R2c.
- CAP_1: Hệ thống không đáp ứng các quy tắc phân cấp cao hơn.
- Ghi đầy đủ các quy tắc phù hợp và lựa chọn cấp cao nhất.
- Phân cấp nội bộ có thể nghiêm ngặt hơn phân loại pháp lý.

## 5. Phê duyệt và bằng chứng

- CAP_1: Chủ hệ thống phê duyệt, yêu cầu EV-HS và EV-TDG.
- CAP_2: Phòng Rủi ro AI phê duyệt; bổ sung DPO nếu xử lý dữ liệu cá nhân. Yêu cầu EV-HS, EV-TDG và các bằng chứng EV-DPIA, EV-MB, EV-NCC theo điều kiện tương ứng.
- CAP_3: Ủy ban Quản trị AI phê duyệt dựa trên báo cáo kiểm định độc lập; bổ sung DPO nếu xử lý dữ liệu cá nhân. Yêu cầu EV-HS, EV-AIIA, EV-DS, EV-KD, EV-MC, EV-GS, EV-CN, EV-PC và các bằng chứng bổ sung theo quy tắc.
- CAM: Phòng Rủi ro AI ghi nhận từ chối, lưu EV-HS để truy vết.
- Chủ hệ thống không tự phê duyệt hệ thống CAP_2 hoặc CAP_3.
- Việc tiếp nhận hồ sơ không đồng nghĩa với cho phép triển khai.

## 6. Sử dụng bị cấm

- Cấm SafeScore sử dụng cảm xúc suy luận từ khuôn mặt hoặc giọng nói để quyết định thưởng và kỷ luật tài xế.
- Cấm DriverFast sử dụng dân tộc, tôn giáo, quốc tịch hoặc biến thay thế như quê quán để quyết định tuyển dụng.
- Cấm chatbot tiết lộ dữ liệu cá nhân của khách hàng cho người không có quyền truy cập.

Kế thừa đầy đủ lý do và phương pháp kiểm tra từ [bài ba sử dụng bị cấm](../../ngay-09/cam-su-dung.md). Đồng thời áp dụng toàn bộ các điều cấm CM1–CM5 trong [quy tắc CaseCo](../../du-lieu/quy-tac-phan-cap.md).

## 7. Sổ đăng ký và tiếp nhận

- Phòng Rủi ro AI quản lý sổ đăng ký tập trung.
- Chủ hệ thống cung cấp và chịu trách nhiệm về tính chính xác của hồ sơ.
- Mọi đề xuất mới hoặc thay đổi mục đích phải được tiếp nhận, sàng lọc cấm, phân cấp, xác định người phê duyệt và bằng chứng cần thiết.
- Cập nhật sổ khi thay đổi phiên bản, mục đích, chủ sở hữu, trạng thái, nhà cung cấp hoặc kết quả kiểm định.
- Rà soát sổ hằng tháng và đối chiếu với các hệ thống đang sử dụng thực tế.

## 8. Giám sát, thẩm định lại, ngoại lệ

- CAP_3: Thẩm định lại sau 12 tháng hoặc khi thay đổi mục đích.
- CAP_2: Thẩm định lại sau 24 tháng hoặc khi thay đổi mục đích.
- CAP_1: Thẩm định lại khi thay đổi mục đích.
- Khi phát hiện sai lệch nghiêm trọng, vi phạm dữ liệu hoặc vượt ngưỡng rủi ro, chủ hệ thống phải thực hiện biện pháp ngăn chặn và báo cáo cấp có thẩm quyền.
- Ngoại lệ phải được ghi nhận, có lý do, thời hạn, biện pháp giảm thiểu và cấp có thẩm quyền phê duyệt. Không cấp ngoại lệ trái với các điều cấm.

**Kế hoạch xử lý ba hệ thống CAP_3:**

- A05: Trưởng bộ phận Quản lý rủi ro chịu trách nhiệm nghiệp vụ phát hiện gian lận. Nhóm Kiểm định mô hình thực hiện kiểm định độc lập với đơn vị vận hành, báo cáo CRO; Ủy ban Quản trị AI quyết định phê duyệt với DPO tham gia theo quy tắc. Rà soát trước hoặc trong tháng 01/2027.
- A08: Trưởng khối Vận hành xác minh trạng thái thực tế và việc thực hiện đề xuất dừng thiết kế trong DPIA Day06. Rà soát trong tháng 12/2026.
- A10: Trưởng phòng Tuyển dụng tài xế xác minh trạng thái phiên bản hiện hành. Không phê duyệt tập huấn luyện chưa đáp ứng Y5, Y6 và không triển khai DriverFast v2 khi hồ sơ chưa được phê duyệt lại. Rà soát trong tháng 01/2027.

Cả ba hệ thống phải được xác minh trạng thái, kiểm định độc lập và trình cấp có thẩm quyền quyết định điều kiện tiếp tục vận hành. Không mặc nhiên coi việc đang được sử dụng là đã được phê duyệt.

**Xử lý Shadow AI:**

- Rà soát A12, A13, A14, A15 trong tháng 12/2026.
- Xác minh nhà cung cấp, dữ liệu gửi ra ngoài, điều kiện bảo mật và phê duyệt sử dụng.
- Đề xuất tạm ngừng cách sử dụng chưa được phê duyệt hoặc có nguy cơ làm lộ dữ liệu cho đến khi đáp ứng yêu cầu kiểm soát.

Các mốc thời gian trên là kế hoạch quản trị đề xuất, không phải bằng chứng đã thực hiện.

## 9. Chủ sở hữu chính sách

- Chủ sở hữu chính sách: Giám đốc Rủi ro (CRO).
- Đơn vị quản lý và cập nhật: Phòng Rủi ro AI.
- Cơ quan phê duyệt chính sách: Ủy ban Quản trị AI.
- Rà soát chính sách hằng năm hoặc khi có thay đổi pháp luật, công nghệ, mục đích sử dụng hoặc sự cố nghiêm trọng.
