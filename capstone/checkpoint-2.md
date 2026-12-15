# Checkpoint 2 · Khung quản trị AI v1 · Thangvipsv4

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Danh mục phân biệt mức tác động tới sinh kế và loại rủi ro pháp lý. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | A10 được xếp CAO ở EU và THAP tại Việt Nam theo phạm vi bài ngày trước. |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Sổ ghi CAP_3, UB_AI và DPO phê duyệt, mốc rà soát 2027-01. Chính sách chặn triển khai khi chưa được duyệt lại. |
| DPIA (Ngày 6) | [DPIA FaceCheck và SafeScore](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/ngay-06/dpia.md) | Bản ngày 6 đánh giá FaceCheck và SafeScore, chỉ dùng làm bằng chứng quy trình. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Đánh giá A10 yêu cầu cập nhật DPIA cho thiết kế từ chối tự động và mở rộng thị trường. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | V2 đạt ngưỡng DI ba chiều, EO tuổi xấu đi và giao thoa còn bất định. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đủ mười mục, ghi rõ dữ liệu giả lập, nhãn lịch sử và quyền xét lại. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | Tác động CAO, VN THAP | EU CAO, VN THAP | EU CAO, VN THAP, CAP_3 | CAP_3 | EU CAO, VN THAP, CAP_3 | CO |
| Tác hại hay chỉ số công bằng chính | Mất cơ hội tuyển dụng | Sàng lọc ảnh hưởng sinh kế | Sổ ghi mục đích tuyển dụng | Từ chối nhầm và sai lệch thị trường mới | DI ≥ 0.80, theo dõi sai số theo nhóm | CO |

## Điểm yếu nhất nhóm tự thấy

Chưa có nhãn năng lực độc lập và chưa kiểm định ngoài thị trường huấn luyện. DANG_CHAY trong sổ mô tả phiên bản hiện hành, TRA_LAI là đề xuất v2. Berlin ở bảng phân loại và Ba Lan trong kế hoạch mở rộng là hai phạm vi được nêu riêng. Chưa có bằng chứng hai nơi cùng vận hành v2. Trong bản tích hợp Day 13, trường han của A10 trong bảng phân loại là 2027-09. Sổ đăng ký ghi mốc rà soát 2027-01. Ưu tiên mốc sớm để xác minh trạng thái với chủ hệ thống.
