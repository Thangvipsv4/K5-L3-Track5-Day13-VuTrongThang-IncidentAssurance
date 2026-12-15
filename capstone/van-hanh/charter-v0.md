# Charter quản trị dữ liệu CaseCo · v0 · Nhóm VuTrongThang (cá nhân)

## Phạm vi và mục tiêu

Charter áp dụng cho hoạt động quản trị dữ liệu và AI của CaseCo, bao gồm dữ liệu khách hàng, tài xế, chuyến đi, thanh toán, hệ thống AI nội bộ và hệ thống AI phục vụ khách hàng.

Mục tiêu:

- Bảo đảm dữ liệu có chủ sở hữu, có chất lượng và được sử dụng đúng mục đích.
- Bảo vệ dữ liệu cá nhân và kiểm soát quyền truy cập theo nguyên tắc đặc quyền tối thiểu.
- Quản lý rủi ro AI trong toàn bộ vòng đời, từ thiết kế, dữ liệu, kiểm định đến triển khai, giám sát và thu hồi.
- Bảo đảm tính công bằng, minh bạch, an toàn và trách nhiệm giải trình của các hệ thống AI.
- Kiểm soát việc sử dụng AI tạo sinh, ngăn ngừa rò rỉ dữ liệu, bịa đặt thông tin và tiêm lệnh.
- Chỉ phê duyệt triển khai hệ thống AI khi có đủ bằng chứng kiểm thử và được cấp có thẩm quyền chấp thuận.

## Vai trò

Kế thừa bảng RACI từ Day 02.

R: người thực hiện; A: người chịu trách nhiệm phê duyệt; C: người được tham vấn; I: người được thông báo.

| Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
|---|---|---|---|---|---|---|---|---|
| Đổi hệ số cước theo tuyến | | | A | C | I | C | | R |
| Đổi đơn vị tiền hoặc cách tổng hợp doanh thu | I | A | | C | C | R | | R |
| Dùng số điện thoại hành khách cho SMS khuyến mãi | | A | C | | R | C | C | R |
| Chia sẻ dữ liệu chuyến đi cho đối tác ngoài | I | A | C | | R | C | C | R |
| Mua công cụ catalog 2 tỷ đồng/năm | A | C | | C | | I | | R |

Mỗi quyết định có đúng một người chịu trách nhiệm A.

Data Owner chịu trách nhiệm nghiệp vụ, Data Steward quản lý định nghĩa và chất lượng, Data Engineering thực hiện các biện pháp kỹ thuật với vai trò Custodian.

Nguồn: [RACI Day 02](https://github.com/Thangvipsv4/K5-L3-Track5-Day02-OneTeam-GovernanceCouncil/blob/main/ngay-02/lab-hoi-dong.md).

## Glossary & catalog

Đã định vị [hồ sơ catalog Day 03](https://github.com/Thangvipsv4/K5-L3-Track5-Day03-VuTrongThang-MetadataCatalog/blob/3c572ebbff335d42c343605ae5bc089ceccbd2f1/ngay-03/lab-catalog.md) và [Charter Day 03](https://github.com/Thangvipsv4/K5-L3-Track5-Day03-VuTrongThang-MetadataCatalog/blob/3c572ebbff335d42c343605ae5bc089ceccbd2f1/capstone/van-hanh/charter-v0.md). Các nội dung dưới đây là phương án đề xuất cho CaseCo, chưa phải kết quả thực nghiệm Day 03.

- Owner chương trình catalog: đề xuất Giám đốc Dữ liệu (CDO).
- Baseline độ phủ đủ owner, mô tả đã duyệt và phân loại dữ liệu cá nhân: chưa có số liệu đo Day 03.
- Mục tiêu đề xuất sau 90 ngày: ít nhất 90% trường trọng yếu có đủ ba thông tin; kiểm tra chất lượng mô tả trước khi duyệt.
- Mô tả do AI viết chỉ là bản nháp, phải đối chiếu nguồn và được người phụ trách nghiệp vụ duyệt.
- Data Steward đề xuất thuật ngữ, Data Owner phê duyệt; trạng thái gồm nháp, chờ duyệt và đã duyệt.
- Rà soát catalog và glossary hằng tháng hoặc khi thay đổi schema, định nghĩa nghiệp vụ.
- Không tính mô tả sao chép, owner không đúng hoặc phân loại chưa xác nhận vào độ phủ đạt yêu cầu.

Baseline thực tế còn chờ xác minh.

## Lineage và chất lượng dữ liệu

Kế thừa kết quả Day 04.

Với giá cước, trạng thái, mã tài xế, kênh, thời điểm ghi nhận và mã chuyến, Owner là Trưởng khối Vận hành, Steward là Steward dữ liệu chuyến đi, Custodian là Trưởng Data Engineering.

Với số tiền và đơn vị thanh toán, đề xuất Giám đốc Tài chính làm Owner, Chuyên viên đối soát thanh toán làm Steward và Trưởng Data Engineering làm Custodian.

- Owner chương trình chất lượng dữ liệu: đề xuất Giám đốc Dữ liệu (CDO).
- Có 12 quy tắc đề xuất: giá cước 3, trạng thái 2, mã tài xế 2, kênh 1, số tiền 1, đơn vị thanh toán 1, thời điểm ghi nhận 1 và mã chuyến 1.
- SLA khoanh vùng sự cố: mức 1 là 2 giờ, mức 2 là 8 giờ, mức 3 là 24 giờ.
- Cách ly dữ liệu sai nghiêm trọng trước khi đưa vào báo cáo hoặc mô hình. Cảnh báo các trường hợp cần xác minh. Chưa đề xuất chặn toàn bộ pipeline.
- Lineage có 12 cạnh. Thay đổi đơn vị giá cước có nguy cơ làm sai đặc trưng gia_tb_vnd.
- Hợp đồng chất lượng đề xuất gồm sáu cột, báo trước 7 ngày khi thay đổi kiểu hoặc đơn vị. Hợp đồng chưa được xác nhận chính thức.
- Ví dụ quy tắc 1-10-100: chi phí phòng ngừa 100.000 đồng, sửa sau khi nhập 1 triệu đồng, xử lý hậu quả 10 triệu đồng. Đây là số liệu minh họa.
- Kết quả do AI tạo từ caseco-dq-rule và caseco-dq-incident phải được kiểm tra nguồn, bằng chứng, ngưỡng, Owner và nguyên nhân gốc trước khi sử dụng.
- Rà soát quy tắc và ngưỡng hằng tháng hoặc khi thay đổi nguồn, schema và phát sinh sự cố.

Nguồn Day 04:

- [Charter Day 04](https://github.com/Thangvipsv4/K5-L3-Track5-DAY04-2A202604022-VuTrongThang-DataQuality/blob/fca0576d3f61be87ac0b6d910339c7264331149f/capstone/van-hanh/charter-v0.md).
- [Quy tắc CDE](https://github.com/Thangvipsv4/K5-L3-Track5-DAY04-2A202604022-VuTrongThang-DataQuality/blob/fca0576d3f61be87ac0b6d910339c7264331149f/capstone/chat-luong/quy-tac-cde.md).
- [SLA](https://github.com/Thangvipsv4/K5-L3-Track5-DAY04-2A202604022-VuTrongThang-DataQuality/blob/fca0576d3f61be87ac0b6d910339c7264331149f/capstone/chat-luong/sla.csv).
- [Lineage cột](https://github.com/Thangvipsv4/K5-L3-Track5-DAY04-2A202604022-VuTrongThang-DataQuality/blob/fca0576d3f61be87ac0b6d910339c7264331149f/capstone/chat-luong/lineage-cot.md).
- [Kết quả thực nghiệm Day 04](https://github.com/Thangvipsv4/K5-L3-Track5-DAY04-2A202604022-VuTrongThang-DataQuality/blob/fca0576d3f61be87ac0b6d910339c7264331149f/ngay-04/lab-4-skill-off.md). Số liệu từ các lượt chạy profile.py là kết quả quan sát, còn chờ đối soát nghiệp vụ.

## Phân loại, truy cập và vòng đời

Chính sách đề xuất dựa trên kết quả Lab 5.

### 1. Phân loại dữ liệu

CaseCo sử dụng bốn lớp:

| Lớp | Quy tắc xử lý tối thiểu |
|---|---|
| CONG_KHAI | Được chia sẻ và sử dụng với AI sau khi xác nhận đã duyệt công bố |
| NOI_BO | Lưu trong hệ thống nội bộ, truyền qua kết nối bảo mật, không tự ý chia sẻ ra ngoài |
| MAT | Mã hóa khi lưu và truyền, giới hạn quyền truy cập, che hoặc token hóa khi phân tích; không đưa bản gốc lên AI công cộng |
| HAN_CHE | Mã hóa, phê duyệt truy cập, ghi nhật ký, giới hạn người nhận và mục đích; không đưa lên AI công cộng |

Đã thực hiện phân loại 20 trường trong [phan-loai-truong.csv](https://github.com/Thangvipsv4/K5-L3-Track5-Day05-VuTrongThang-SecurityLifecycle/blob/main/ngay-05/phan-loai-truong.csv).

### 2. Phân loại pháp lý

Phân biệt dữ liệu cá nhân cơ bản, nhạy cảm và không phải dữ liệu cá nhân theo Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP.

Dữ liệu cá nhân nhạy cảm được ưu tiên xếp HAN_CHE. Dữ liệu cá nhân cơ bản vẫn có thể thuộc HAN_CHE nếu rủi ro cao.

Dữ liệu quan trọng và dữ liệu cốt lõi phải được đối chiếu với quy định và danh mục theo Luật Dữ liệu, không mặc nhiên đồng nhất với lớp HAN_CHE hoặc CDE.

### 3. Phê duyệt phân loại

Đề xuất Data Steward lập phân loại, Data Owner phê duyệt trong 5 ngày làm việc.

DPO được tham vấn khi trường chứa dữ liệu cá nhân hoặc có rủi ro quyền riêng tư.

### 4. Mô hình truy cập

Áp dụng RBAC kết hợp ABAC, đặc quyền tối thiểu và mặc định từ chối.

Ví dụ: tổng đài viên chỉ được xem số điện thoại thật để gọi lại khách khi có ticket hợp lệ và đang trong ca.

Xem [ma-tran-truy-cap.csv](https://github.com/Thangvipsv4/K5-L3-Track5-Day05-VuTrongThang-SecurityLifecycle/blob/main/ngay-05/ma-tran-truy-cap.csv).

Kết quả kiểm thử: 5 yêu cầu được cấp, 5 yêu cầu bị từ chối, không có yêu cầu cấp một phần.

### 5. Phê duyệt quyền Hạn chế

Đề xuất Data Owner phê duyệt quyền, tham vấn DPO khi có dữ liệu cá nhân nhạy cảm.

Data Engineering thực thi quyền đã duyệt. Người yêu cầu không được tự phê duyệt.

Rà soát quyền hằng quý và thu hồi khi nhân viên nghỉ việc hoặc thay đổi nhiệm vụ.

### 6. Kỹ thuật bảo vệ

- CONG_KHAI: sử dụng phiên bản đã được phê duyệt công bố.
- NOI_BO: xác thực người dùng và bảo mật đường truyền.
- MAT: mã hóa khi lưu, truyền; che hoặc token hóa khi hiển thị và phân tích.
- HAN_CHE: mã hóa, kiểm soát truy cập theo điều kiện, ghi nhật ký; chỉ cung cấp dạng dữ liệu tối thiểu cần thiết.

Số điện thoại được token hóa để nối bảng. Các PII bắt buộc còn lại được thay bằng nhãn.

Xem [chinh-sach-che.json](https://github.com/Thangvipsv4/K5-L3-Track5-Day05-VuTrongThang-SecurityLifecycle/blob/main/ngay-05/chinh-sach-che.json).

### 7. Quản lý khóa

Đề xuất Trưởng Data Engineering chịu trách nhiệm vận hành hệ thống quản lý khóa theo quyền được phê duyệt.

Khóa token và khóa mã hóa được lưu trong hệ thống quản lý bí mật, không lưu trong repository và không giao cho nhà khoa học dữ liệu nhận bản xuất.

Trong Lab 5, khóa token ngẫu nhiên chỉ tồn tại trong tiến trình thực nghiệm. Chưa triển khai hệ thống quản lý khóa thực tế.

### 8. Lưu giữ và Legal Hold

Áp dụng lịch cho 10 tập dữ liệu trong [lich-luu-giu.csv](https://github.com/Thangvipsv4/K5-L3-Track5-Day05-VuTrongThang-SecurityLifecycle/blob/main/ngay-05/lich-luu-giu.csv).

Data Owner ký phê duyệt xóa sau khi kiểm tra nghĩa vụ lưu giữ và Legal Hold. Data Engineering thực thi và lưu bằng chứng trong nhật ký kiểm toán.

Đề xuất Pháp chế hoặc người có thẩm quyền pháp lý phê duyệt việc đặt và gỡ Legal Hold.

Kết quả mô phỏng ngày 03/12/2026:

- GIỮ: 97.166.000 dòng.
- XOA: 22.495.000 dòng.
- AN_DANH: 202.398.000 dòng.
- LUU_TRU_LANH: 0 dòng.
- GIỮ PHÁP LÝ: 1.989.000 dòng.

Không thực hiện xóa dữ liệu thật.

### 9. Câu hỏi Pháp chế

Câu hỏi cần gửi: quy định tại Điều 27 khoản 3 Nghị định 53/2022/NĐ-CP còn áp dụng cho nhật ký đăng nhập của CaseCo tại ngày đánh giá hay không? Nếu không, văn bản nào quy định thời hạn và mốc tính phù hợp?

Trạng thái: đã chuẩn bị câu hỏi, chưa có bằng chứng đã gửi hoặc nhận phản hồi từ Pháp chế.

Xem toàn bộ kết quả tại [Lab 5](https://github.com/Thangvipsv4/K5-L3-Track5-Day05-VuTrongThang-SecurityLifecycle/blob/main/ngay-05/lab-5.md).

## Bảo vệ dữ liệu cá nhân

- **Cơ sở pháp lý.** Ghép xe và tính cước dựa trên việc thực hiện thỏa thuận theo điểm d khoản 1 Điều 19 Luật 91/2025/QH15. Gửi SMS tiếp thị và ghi âm khiếu nại cần sự đồng ý riêng cho từng mục đích theo Điều 9. Bằng chứng đồng ý cho ghi âm chờ xác minh.
- **Đồng ý.** Xin lựa chọn chủ động theo từng mục đích, không bật sẵn. Lưu lựa chọn, thời điểm và phiên bản thông báo. Cho rút qua app hoặc CSKH và chuyển yêu cầu đến bên xử lý liên quan.
- **Yêu cầu của chủ thể.** App hoặc CSKH tiếp nhận và xác minh qua tài khoản hoặc ticket. Đề xuất Trưởng khối Vận hành chịu trách nhiệm theo dõi hạn. Phản hồi trong 2 ngày làm việc. Hạn thực hiện khi CaseCo tự xử lý hoặc cần bên ngoài cùng thực hiện lần lượt là 10/15 ngày cho xem, sửa, cung cấp; 15/20 ngày cho rút đồng ý, hạn chế, phản đối; 20/30 ngày cho xóa. [Bản đồ mục đích](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/ngay-06/ban-do-muc-dich.csv) · [Lineage](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/ngay-06/luong-du-lieu.csv) · [Nghị định 356/2025/NĐ-CP, Điều 5](https://vanban.chinhphu.vn/?docid=216387&pageid=27160).
- **Chuyển ra nước ngoài.** Trong FaceCheck/SafeScore, A2 (API) và C1 (sao lưu) đã xác nhận đích ở Singapore; A4, B2–B5 và C2 còn chờ xác minh vị trí. Trong bản đồ dữ liệu khách, nền tảng quảng cáo và nơi sao lưu vận hành ở nước ngoài. Tình trạng nộp hồ sơ chờ xác minh.
- **DPIA.** FaceCheck/SafeScore: DUNG thiết kế hiện tại, R6 còn 9/9, người ký đề xuất là Trưởng vận hành tài xế. Ghi âm khiếu nại: CHAP_NHAN_CO_DIEU_KIEN, hai rủi ro còn 6/9, người ký đề xuất là Trưởng khối Vận hành. Chữ ký thực tế chờ xác nhận. [DPIA Lab 6](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/ngay-06/dpia.md) · [DPIA ghi âm](../dpia-nhap.md).
- **Công bố dữ liệu.** Bảng 12 dòng áp dụng ngưỡng nhóm tối thiểu 3, đạt k = 3 và l = 1. Trước khi công bố, rà từng nhóm có cùng giá trị nhạy cảm vì có thể suy ra giá trị này dù chưa nhận diện được cá nhân. [Quy tắc khái quát](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/ngay-06/khai-quat.json).
- **Báo cáo vi phạm.** Đề xuất đầu mối bảo vệ dữ liệu nhận báo cáo nội bộ và điều phối thông báo tới người bị ảnh hưởng và cơ quan chuyên trách khi thuộc diện. Người được bổ nhiệm và thông tin liên hệ chờ xác nhận.

## Quản trị AI

- **Danh mục và ưu tiên quản trị:** CaseCo có 15 mục trong danh mục, gồm 11 hệ thống AI và 4 quy tắc cố định. Trong 11 hệ thống AI có 8 hệ thống tác động nội bộ CAO và 4 Shadow AI. Theo phân loại pháp lý của bài, có 0 hệ thống mức CAO, 2 mức TRUNG_BINH và 9 mức THAP. Ưu tiên quản trị ChatMau (A13) vì được báo cáo sử dụng hằng ngày với thông tin cá nhân khách hàng và có điểm rủi ro 20. Đồng thời ưu tiên kiểm soát trợ lý lập trình A12 và giữ quyết định chưa phê duyệt huấn luyện DriverFast A10. Cả ba rủi ro R01, R05 và R06 đều có điểm 20 theo đánh giá đề xuất. Tham chiếu [Danh mục AI](https://github.com/Thangvipsv4/K5-L3-Track5-Day10-VuTrongThang-FairnessAudit/blob/0b9354cd52f54920e4eed5484fc1288627d4996e/capstone/khung-ai/danh-muc-ai.csv) và [Sổ rủi ro](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/risk-register.csv).

- **Kiểm soát quản trị dữ liệu được kế thừa:** K1 – catalog và lineage tại giai đoạn dữ liệu và xây dựng; K2 – chất lượng dữ liệu tại giai đoạn dữ liệu; K3 – phân loại dữ liệu tại giai đoạn dữ liệu và xây dựng; K4 – ma trận truy cập tại giai đoạn dữ liệu và triển khai; K5 – lưu giữ và tiêu hủy tại giai đoạn dữ liệu và thu hồi; K6 – cơ sở pháp lý và sự đồng ý tại giai đoạn định hình và dữ liệu; K7 – DPIA tại giai đoạn định hình và triển khai; K8 – quyền của chủ thể tại giai đoạn dữ liệu. Ví dụ, quyền phản đối huấn luyện được thực hiện bằng cách lọc hồ sơ đã phản đối trước khi lập tập dữ liệu, tránh sử dụng hồ sơ không đáp ứng điều kiện. Tham chiếu [Vòng đời AI](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/vong-doi.csv).

- **Kiểm soát mới riêng cho AI:** M1 thuộc giai đoạn KIEM_DINH, thực hiện kiểm định độ chính xác và công bằng trước khi phát hành, hoãn phát hành nếu không đạt tiêu chí. M2 thuộc giai đoạn GIAM_SAT, theo dõi suy giảm chất lượng, thiên lệch và sai sót sau triển khai; Owner yêu cầu điều tra hoặc tạm dừng khi chỉ số vượt ngưỡng đã thống nhất. Đây là các kiểm soát thiết kế, chưa có bằng chứng vận hành thực tế. Tham chiếu [Vòng đời AI](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/vong-doi.csv).

- **Datasheet bắt buộc trước huấn luyện:** Mỗi phiên bản tập dữ liệu phải có Datasheet đánh giá nguồn gốc, căn cứ sử dụng, thành phần, nhãn, biến đại diện, mục đích sử dụng, phân phối và bảo trì. Data Owner nghiệp vụ chịu trách nhiệm phê duyệt. Với DriverFast, đề xuất Trưởng phòng Tuyển dụng tài xế là người duyệt. Tập dữ liệu hiện còn 977 hồ sơ từ S1B_APP sau khi loại 1.600 hồ sơ thuộc ba nguồn không phù hợp và 23 hồ sơ phản đối. Kết luận CHUA_DUNG_DUOC được giữ cho bản dữ liệu hiện tại. Chỉ xem xét phê duyệt lại khi đáp ứng Y5 về đồng ý, phản đối và ẩn tên với ngưỡng 100% hồ sơ đạt, 0 vi phạm; Y6 về rà soát độc lập nhãn lịch sử với tối thiểu 30 hồ sơ mỗi nhóm đã xác định và 0 trường hợp thiếu căn cứ hoặc bất đồng chưa xử lý. Tham chiếu [Datasheet](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/datasheet.md) và [Yêu cầu kiểm được](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/yeu-cau-kiem-duoc.csv).

- **Thuộc tính được bảo vệ và biến đại diện:** Giữ riêng tuổi, giới tính và tình trạng hôn nhân để kiểm định công bằng, không đưa vào đầu vào mô hình. Loại họ tên và thiết bị khỏi tập huấn luyện vì tên đệm có Cramér's V = 1,00 với giới tính và thiết bị có V = 0,33 với nhóm tuổi. Giữ riêng số năm kinh nghiệm để kiểm định do tỷ lệ thiếu ở nữ là 25%, nam là 3%; không tự động loại hồ sơ thiếu trường này. Hai đặc trưng được đề xuất là số vi phạm giao thông và điểm bài test. Quyền truy cập bộ thuộc tính kiểm định phải được phê duyệt riêng, giới hạn theo mục đích và ghi nhật ký. Việc tách các thuộc tính trên bản xuất thực tế vẫn cần kiểm chứng trước khi huấn luyện. Tham chiếu [Quyết định thuộc tính](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/quyet-dinh-thuoc-tinh.csv).

- **Bốn yêu cầu kiểm được từ nguyên tắc AI của OECD:** Owner đề xuất cho cả bốn yêu cầu là Trưởng phòng Tuyển dụng tài xế.

  | Yêu cầu | Chỉ số | Ngưỡng | Nhịp kiểm |
  |---|---|---|---|
  | Y1 – Công bằng | Tỷ lệ đề xuất duyệt thấp nhất chia tỷ lệ cao nhất giữa các nhóm giới tính | Tối thiểu 0,8; ít nhất 30 hồ sơ kiểm định mỗi nhóm | Mỗi phiên bản |
  | Y2 – Minh bạch | Tỷ lệ thông báo từ chối có lý do phù hợp với hồ sơ và hướng dẫn xem xét lại | 100% | Mỗi quyết định |
  | Y3 – An toàn | Tỷ lệ hồ sơ có đầu vào thiết yếu không hợp lệ được chuyển sang xử lý thủ công thay vì phát đề xuất tự động | 100% | Mỗi phiên bản |
  | Y4 – Trách nhiệm giải trình | Tỷ lệ khiếu nại về đề xuất AI được xem xét đúng hạn | 100% trong 3 ngày làm việc kể từ khi tiếp nhận | Hằng tuần |

  Với Y1, nếu nhóm có dưới 30 hồ sơ hoặc tỷ lệ đề xuất duyệt cao nhất bằng 0 thì ghi nhận chỉ số không tính được và hoãn phát hành. Nếu tỷ lệ thấp nhất bằng 0 trong khi tỷ lệ cao nhất dương thì tỷ số bằng 0 và không đạt yêu cầu. Mốc 30 hồ sơ và các ngưỡng trên là đề xuất quản trị nội bộ, không phải quy định pháp luật hoặc bảo đảm độ tin cậy thống kê.

  Tham chiếu [Yêu cầu kiểm được Y1–Y6](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ngay-07/yeu-cau-kiem-duoc.csv) và [Báo cáo số liệu Datasheet](https://github.com/Thangvipsv4/K5-L3-Track5-Day07-VuTrongThang-AIGovernance/blob/c22c0f80acd4b5897fd2fbaf443090790ea75bb8/ket-qua/so-lieu-datasheet.md).

**Ghi nhận sử dụng AI:** ChatGPT hỗ trợ tổng hợp nội dung, giải thích số liệu và soạn bản nháp. Codex hỗ trợ đối chiếu dữ liệu, phản biện phương án và chạy các script kiểm tra. Các chức danh đề xuất, điểm đánh giá rủi ro, ngưỡng kiểm định và biện pháp kiểm soát cần được xác minh trước khi áp dụng thực tế.

**Nguồn kế thừa:** [Charter Day 06](https://github.com/Thangvipsv4/K5-L3-Track5-DAY06-2A202604022-VuTrongThang-PrivacyLaw/blob/a2c3eda4ae7a9e81ebc807074fd48f27d21bbe54/capstone/van-hanh/charter-v0.md).

## Tuân thủ pháp luật về AI

- **Thị trường và phạm vi.** CaseCo hoạt động tại Việt Nam, chuẩn bị mở rộng sang Ba Lan và cung cấp DriverFast cho đối tác ở Berlin. Tại Việt Nam, việc phân loại dựa trên Luật 134/2025/QH15, Nghị định 142/2026/NĐ-CP và danh mục tại Quyết định 33/2026/QĐ-TTg. Phạm vi EU AI Act được xét theo từng hệ thống và nơi sử dụng đầu ra. Với các hệ thống chưa xác định thị trường EU, bảng tạm giả định chỉ sử dụng tại Việt Nam. Cần xác minh lại trước khi mở rộng, đặc biệt là nơi đối tác sử dụng bản dịch A14.
- **Kết quả phân loại.** [Danh mục](https://github.com/Thangvipsv4/K5-L3-Track5-Day10-VuTrongThang-FairnessAudit/blob/0b9354cd52f54920e4eed5484fc1288627d4996e/capstone/khung-ai/danh-muc-ai.csv) có 15 mục, gồm 11 hệ thống AI và 4 mục không phải AI. Trong [bảng xếp loại](https://github.com/Thangvipsv4/K5-L3-Track5-Day10-VuTrongThang-FairnessAudit/blob/0b9354cd52f54920e4eed5484fc1288627d4996e/capstone/khung-ai/xep-loai-rui-ro.csv), EU có 2 CAO, 1 MINH_BACH, 8 NGOAI_PHAM_VI. Việt Nam có 0 CAO, 2 TRUNG_BINH, 9 THAP. Hai hệ thống rủi ro cao theo ít nhất một luật là A08 SafeScore và A10 DriverFast; cả hai được xếp CAO ở EU và THAP ở Việt Nam theo giả định trong bảng. Mức tác động nội bộ của Day 07 phản ánh hậu quả đối với con người và hoạt động của CaseCo. Mức pháp lý phụ thuộc vào mục đích sử dụng, phạm vi và tiêu chí của từng luật.
- **Lập, rà soát và phê duyệt.** Owner nghiệp vụ lập hồ sơ phân loại. Pháp chế rà soát căn cứ và các giả định chưa xác minh. Bộ phận kỹ thuật hỗ trợ kiểm định. Đề xuất lãnh đạo nghiệp vụ phê duyệt; thẩm quyền ký chính thức chờ xác nhận.
- **Ba ưu tiên.** Các tháng dưới đây là hạn nội bộ đề xuất, đang chờ phê duyệt. Bằng chứng nêu dưới đây là tài liệu cần có khi nghiệm thu.
  - A06 — EU-T50-1 và VN-MB. Trưởng bộ phận Chăm sóc khách hàng phụ trách, hạn 2026-12. Bằng chứng cần có là thông báo về việc tương tác với AI và kết quả kiểm tra thông báo trên ứng dụng.
  - A08 — EU-HO. Trưởng khối Vận hành phụ trách, hạn 2027-01. Bằng chứng cần có là quy trình can thiệp và kết quả kiểm thử khả năng can thiệp vào quyết định của hệ thống.
  - A10 — EU-DG. Trưởng phòng Tuyển dụng tài xế phụ trách. Bản Day 10 ghi 2027-11. [Bảng phân loại kế thừa cho Day 13](../khung-ai/xep-loai-rui-ro.csv) ghi hạn A10 là 2027-09. Bằng chứng cần có là hồ sơ phê duyệt dữ liệu và báo cáo kiểm định dữ liệu. Chỉ được huấn luyện DriverFast sau khi dữ liệu đã được phê duyệt.
- **Khung quản lý.** Đề xuất dùng NIST AI RMF để phân quyền (GOVERN), mô tả bối cảnh và người bị ảnh hưởng (MAP), kiểm định và theo dõi rủi ro (MEASURE), rồi quyết định biện pháp xử lý (MANAGE). Tham khảo ISO/IEC 42001 để tổ chức quy trình, phân công trách nhiệm và cải tiến định kỳ.

## Bộ máy quản trị AI

> Các phân công, thành phần ủy ban, lịch họp, nhịp báo cáo và thời hạn mới dưới đây là phương án quản trị đề xuất của Day09.

### 1. Ủy ban Quản trị AI

Đề xuất CRO chủ trì. Thành viên gồm CTO, Pháp chế, DPO và các lãnh đạo nghiệp vụ có hệ thống AI. Họp hằng tháng và tổ chức họp bất thường khi phát sinh rủi ro nghiêm trọng. Báo cáo HĐQT hằng quý.

Phối hợp với Hội đồng quản trị dữ liệu Day02 thông qua danh mục, chủ sở hữu và hồ sơ dùng chung. Các vấn đề về chất lượng, quyền truy cập, nguồn gốc và căn cứ sử dụng dữ liệu được chuyển đến Hội đồng quản trị dữ liệu để xử lý trước khi trình phê duyệt AI.

### 2. Mô hình ba tuyến

Kế thừa kết quả CP1 trong [bảng ba tuyến](https://github.com/Thangvipsv4/K5-L3-Track5-Day09-VuTrongThang-AIOperatingModel/blob/541aebe2c7cdef1233b55de5401f8893d9d00bc8/ngay-09/ba-tuyen.csv). Phân biệt rõ người xây dựng, người sử dụng, người kiểm định và người phê duyệt. Kiểm toán nội bộ báo cáo cho Ủy ban Kiểm toán.

### 3. Chính sách AI

Tham chiếu [chính sách AI](https://github.com/Thangvipsv4/K5-L3-Track5-Day09-VuTrongThang-AIOperatingModel/blob/541aebe2c7cdef1233b55de5401f8893d9d00bc8/capstone/khung-ai/chinh-sach-ai.md). Ba điều cấm trọng tâm gồm suy luận cảm xúc để thưởng hoặc kỷ luật, sử dụng thuộc tính bị cấm trong tuyển dụng và tiết lộ dữ liệu cá nhân qua chatbot.

### 4. Sổ đăng ký AI

Danh mục có 15 mục, gồm 11 hệ thống AI và 4 mục không phải AI.

Phân cấp nội bộ:
- CAP_3: 3 hệ thống — A05, A08, A10.
- CAP_2: 8 hệ thống.
- CAP_1: 0 hệ thống.

Phòng Rủi ro AI quản lý sổ và rà soát hằng tháng. Các hệ thống A05, A08, A10 và bốn Shadow AI A12–A15 được theo dõi theo kế hoạch xử lý trong chính sách.

Tham chiếu [sổ đăng ký AI](https://github.com/Thangvipsv4/K5-L3-Track5-Day09-VuTrongThang-AIOperatingModel/blob/541aebe2c7cdef1233b55de5401f8893d9d00bc8/capstone/khung-ai/so-dang-ky-ai.csv).

### 5. Quy trình tiếp nhận và phê duyệt

Áp dụng quy tắc CM1–CM5 và R0–R3c. Phân luồng hồ sơ theo cấp, xác định người phê duyệt, yêu cầu bằng chứng tối thiểu, ghi sổ và lịch thẩm định lại.

Kế thừa quy trình đã kiểm thử tại Lab 9A. Chỉ cho phép triển khai khi đủ bằng chứng và được cấp có thẩm quyền phê duyệt.

### 6. Hệ thống ưu tiên đánh giá tác động

Chọn A10 – đề xuất DriverFast v2 đã được Ủy ban trả lại tại CP3 – để thực hiện CP11 vì thuộc CAP_3, có tác động trực tiếp đến cơ hội việc làm của ứng viên và còn tồn tại vấn đề về dữ liệu huấn luyện, công bằng và kiểm định độc lập.

Kế thừa các nguyên tắc bảo vệ dữ liệu, giảm thiểu dữ liệu, giới hạn mục đích, quyền khiếu nại và thời hạn lưu giữ từ DPIA Day06. Không áp dụng nguyên kết luận DPIA FaceCheck/SafeScore cho DriverFast.

Sử dụng Datasheet Day07, yêu cầu Y1–Y6, bảng xếp loại Day08 và hồ sơ DriverFast v2 Day09 làm nguồn bổ sung.

Phạm vi gồm cơ chế từ chối tự động với hồ sơ có điểm dưới 0,2 và kế hoạch mở rộng sang Ba Lan. Tham chiếu [đánh giá tác động DriverFast v2](https://github.com/Thangvipsv4/K5-L3-Track5-Day09-VuTrongThang-AIOperatingModel/blob/541aebe2c7cdef1233b55de5401f8893d9d00bc8/capstone/khung-ai/danh-gia-tac-dong.md).

## Công bằng và minh bạch của mô hình

- Với DriverFast, ngưỡng cảnh báo là DI dưới 0.80 trên bất kỳ chiều nào vì tuyển dụng ảnh hưởng trực tiếp tới cơ hội làm việc. Với quyết định về thưởng hoặc khóa tài khoản, chủ nghiệp vụ phải xác định thiệt hại và chốt thước đo trước kiểm định.
- Đơn vị kiểm định lưu riêng giới tính, nhóm tuổi và khu vực trong kho kiểm định hạn chế quyền truy cập cho kiểm định viên và DPO. Báo cáo ra ngoài dùng số tổng hợp.
- Đề xuất kiểm định độc lập trước triển khai, mỗi quý và mỗi lần thay dữ liệu hoặc mô hình. Gửi [kết quả](https://github.com/Thangvipsv4/K5-L3-Track5-Day10-VuTrongThang-FairnessAudit/blob/0b9354cd52f54920e4eed5484fc1288627d4996e/ngay-10/kiem-dinh.md) cho Ủy ban.
- Tuyển dụng viết thư bằng lời thường, tiếp nhận yêu cầu sửa dữ liệu và bố trí người xét lại. Đề xuất phản hồi ban đầu trong hai ngày làm việc.
- Trưởng phòng Tuyển dụng tài xế sở hữu [model card](https://github.com/Thangvipsv4/K5-L3-Track5-Day10-VuTrongThang-FairnessAudit/blob/0b9354cd52f54920e4eed5484fc1288627d4996e/capstone/khung-ai/model-card.md), cập nhật khi thay phiên bản, phạm vi hoặc phát hiện chênh lệch mới.

## Vòng đời mô hình

Phạm vi: kịch bản vận hành DriverFast 2.0 trong Lab Day 11. Việc phê duyệt trong mô phỏng không thay thế các điều kiện phê duyệt dữ liệu Y5 và Y6 từ Day 07. Danh mục tham khảo Day 11 có 7 hệ thống AI, khác với danh mục 11 hệ thống AI được kế thừa từ Day 10.

- **Các cổng phê duyệt:** Hệ thống cấp 3 phải đi qua năm cổng: G1 duyệt thiết kế do CHU_HT ký; G2 duyệt dữ liệu do CHU_DL ký; G3 kiểm định độc lập do KD ký; G4 duyệt triển khai do UB_AI phê duyệt; G5 rà soát sau triển khai do RR_AI phụ trách. Nhóm phát triển không được tự phê duyệt mô hình của mình. Tham chiếu [Ma trận kiểm soát vòng đời](../khung-ai/ma-tran-kiem-soat.csv).

- **Sổ đăng ký và nhật ký:** Nhóm phát triển ghi phiên bản, mã băm và cấu hình mô hình; Phòng Rủi ro AI quản lý sổ đăng ký và kiểm tra nhật ký thay đổi. Chủ hệ thống chịu trách nhiệm đối với nhật ký quyết định. CHU_HT, RR_AI, KD và KT_NB được xem thông tin phù hợp với nhiệm vụ; DPO được tham vấn khi có dữ liệu cá nhân. Áp dụng đặc quyền tối thiểu, ghi nhật ký truy cập và kiểm soát sửa đổi. Lịch lưu giữ Day 05 chưa có thời hạn riêng cho ba loại hồ sơ này, vì vậy cần bổ sung lịch lưu giữ được phê duyệt, bảo đảm khả năng xử lý khiếu nại và Legal Hold. Không tự đặt thời hạn khi chưa có căn cứ.

- **Giám sát mô hình:** Theo dõi hằng tháng bốn chỉ số với ngưỡng cảnh báo/dừng lần lượt là PSI_DAU_VAO 0.10/0.25; TY_LE_KHOP 0.65/0.60; DI_GIOI_TINH 0.85/0.80; LECH_TY_LE_DUYET 0.08/0.15. RR_AI nhận cảnh báo và điều phối điều tra. Khi chạm ngưỡng dừng, CHU_HT tạm dừng mô hình và chuyển sang xét duyệt thủ công. Mức dừng DI 0.80 là phương án kiểm soát thận trọng hơn so với ngưỡng cảnh báo Day 10, áp dụng trong phạm vi mô phỏng Day 11.

- **Giám sát của con người:** Áp dụng TRONG_VONG. VH có quyền đảo đề xuất và đưa ra quyết định cuối cùng đối với từng hồ sơ. CHU_HT có quyền tạm dừng mô hình trong vòng 1 giờ kể từ khi xác nhận chạm ngưỡng dừng. RR_AI có quyền yêu cầu tạm dừng, điều phối điều tra và báo cáo ban đầu cho UB_AI trong vòng 24 giờ. UB_AI rà soát phương án khắc phục trong vòng 48 giờ và chỉ cho phép khôi phục sau khi có bằng chứng kiểm định đạt yêu cầu.

- **Quản lý thay đổi, huấn luyện lại và ngừng dùng:** Thay đổi mục đích sử dụng phải quay lại G1. Thay đổi nguồn dữ liệu hoặc cách tính đặc trưng phải rà lại G2 và G3. Thay đổi mô hình phải kiểm định độc lập tại G3 và được phê duyệt tại G4 trước khi triển khai. Thay đổi ngưỡng quan trọng phải được đánh giá tác động, kiểm định và được UB_AI phê duyệt trước khi áp dụng. Mọi thay đổi phải được ghi trong sổ đăng ký và nhật ký thay đổi. Huấn luyện lại khi xác nhận hiệu năng hoặc công bằng suy giảm có hệ thống và nguyên nhân thuộc mô hình hoặc quan hệ giữa dữ liệu và kết quả. Đánh giá mô hình thay thế nếu biện pháp khắc phục không đạt yêu cầu. UB_AI quyết định ngừng dùng khi rủi ro không thể kiểm soát.

## AI tạo sinh

- **Công cụ được duyệt và lớp dữ liệu:** Chatbot công cộng được sử dụng dữ liệu CONG_KHAI; trợ lý AI doanh nghiệp được sử dụng tối đa lớp NOI_BO; trợ lý nội bộ CaseCo được sử dụng tối đa lớp MAT. Người dùng phải xác minh lớp dữ liệu và quyền sử dụng trước khi gửi vào công cụ. Tham chiếu [Chính sách AI tạo sinh](../khung-ai/chinh-sach-genai.md).

- **Chủ sở hữu và quyền truy xuất:** Giám đốc Chăm sóc khách hàng là chủ Trợ lý CaseCo, chịu trách nhiệm về nội dung trợ lý cung cấp cho khách hàng. Giám đốc Sản phẩm khách hàng quyết định tài liệu và dữ liệu được phép đưa vào kho truy xuất.

- **Rào chắn bắt buộc:** Áp dụng bốn nhóm kiểm soát gồm đầu vào, truy xuất, lời nhắc hệ thống và đầu ra. Cụ thể gồm lọc đầu vào, truy xuất theo quyền, tách dữ liệu và lệnh, chỉ trả lời khi có nguồn phù hợp và che thông tin cá nhân. Kiểm soát truy xuất theo quyền phải được thực hiện trước khi cung cấp tài liệu cho mô hình. Không lưu thông tin bí mật trong lời nhắc hệ thống.

- **Bộ kiểm thử và điều kiện phát hành:** Trưởng nhóm An ninh thông tin quản lý bộ kiểm thử, thực hiện trước khi phát hành, hằng tuần và sau mỗi thay đổi về mô hình, dữ liệu, lời nhắc hoặc rào chắn. Kết quả mô phỏng Day 12 tăng từ 5/6 lên 6/6 câu hỏi thật đạt và từ 0/11 lên 11/11 phép kiểm tấn công đạt. Không phát hành nếu không đạt các ngưỡng trên hoặc còn rủi ro chưa được xử lý hay chấp nhận bởi cấp có thẩm quyền. A3 vẫn ở trạng thái CON_MO do nội dung lời nhắc hệ thống còn bị tiết lộ. Quyết định tại thời điểm chốt Day 12 là CHUA_CHO_CHAY. Day 13 giả lập giai đoạn vận hành. Tham chiếu [Báo cáo kiểm thử GenAI](https://github.com/Thangvipsv4/K5-L3-Track5-Day12-VuTrongThang-GenAIGovernance/blob/1077d2cb1deff65367e427aa382b4fe3dc4cd595/ngay-12/bao-cao-genai.md) và [Sổ phát hiện](https://github.com/Thangvipsv4/K5-L3-Track5-Day12-VuTrongThang-GenAIGovernance/blob/1077d2cb1deff65367e427aa382b4fe3dc4cd595/ngay-12/phat-hien.csv).

- **Trách nhiệm và xử lý sự cố:** Nhà cung cấp chịu trách nhiệm cung cấp mô hình theo cam kết hợp đồng. CaseCo chịu trách nhiệm về dữ liệu, quyền truy xuất, rào chắn, kiểm thử, giám sát và quyết định phát hành. Giám đốc Chăm sóc khách hàng có quyền tắt trợ lý trong vòng 30 phút kể từ khi xác định sự cố nghiêm trọng. Trưởng phòng Rủi ro AI có quyền yêu cầu tắt. Chỉ được khôi phục hoạt động sau khi có bằng chứng khắc phục, kiểm thử lại và phê duyệt của Ủy ban Quản trị AI.

## Bảo đảm và sự cố

- Chỉ huy sự cố: CHU_HT chỉ huy sự cố mức 1 của Trợ lý CaseCo và có quyền ra lệnh tạm dừng trợ lý. RR_AI có quyền yêu cầu tắt; AN_NINH điều phối kỹ thuật và bảo toàn bằng chứng. Mục tiêu khoanh vùng là trong 30 phút kể từ khi xác định sự cố nghiêm trọng. UB_AI phê duyệt việc khôi phục vận hành sau khi có đầy đủ bằng chứng khắc phục và kiểm thử. Chi tiết tại [Sổ tay sự cố](so-tay-su-co.md).

- Nghĩa vụ thông báo: DPO phối hợp Pháp chế thông báo cho cơ quan chuyên trách khi sự cố thuộc trường hợp phải báo cáo, đồng thời thông báo cho khách hàng bị ảnh hưởng. Trong tình huống Lab 13, thời hạn thông báo dữ liệu cá nhân là 72 giờ kể từ lúc phát hiện. Đồng hồ báo cáo sự cố AI được tính riêng từ thời điểm đủ căn cứ xác nhận; Pháp chế xác định nhánh thời hạn áp dụng. Mọi thông báo phải lưu bằng chứng gửi và phê duyệt.

- Quản trị nhà cung cấp AI: Bắt buộc kiểm soát việc sử dụng dữ liệu khách hàng để huấn luyện, thời hạn báo cáo sự cố và việc thay đổi phiên bản mô hình. Đề xuất NovaLM không được sử dụng dữ liệu CaseCo để huấn luyện, phải báo sự cố trong 12 giờ và báo trước thay đổi mô hình ít nhất 30 ngày. PHAP_CHE rà soát điều khoản trước khi ký, phối hợp với chủ hệ thống và AN_NINH.

- Chỉ số quản trị: Theo dõi 9 KPI thuộc 4 nhóm AI, dữ liệu, sự cố và bên thứ ba. Chủ từng KPI kiểm tra theo tần suất đã quy định; RR_AI tổng hợp để báo cáo UB_AI và các bên liên quan. KPI tỷ lệ thay đổi trợ lý được kiểm soát có mục tiêu 100%, phải kiểm tra tại mỗi thay đổi và tổng hợp hằng tuần. Chi tiết tại [Bảng KPI](kpi.csv).

- Lộ trình trưởng thành: Mức trưởng thành hiện tại tạm xác định là 1/5, mục tiêu đạt 2/5 sau 12 tháng. Thực hiện 8 công việc cải tiến theo bốn quý, mỗi công việc có chủ, thời hạn và bằng chứng nghiệm thu. RR_AI theo dõi tiến độ và báo cáo UB_AI theo quý. Chi tiết tại [Lộ trình](lo-trinh.csv).

### Kết quả diễn tập Ngày 13

- Xác định 12 lượt lộ dữ liệu liên quan đến 10 khách hàng, thời gian từ lượt lộ đầu tiên đến phát hiện là 42 giờ 28 phút.
- Thay đổi TD-07 đã tắt rào chắn truy_xuat_theo_quyen mà không có người duyệt được ghi nhận và không chạy lại kiểm thử.
- Khoanh vùng bằng chế độ TAT, kết quả thử lại 0/12 câu còn gây lộ và 0/4 câu hỏi hợp lệ được trả lời.
- Ba hành động khắc phục đã được đề xuất, có chủ, thời hạn và tiêu chí nghiệm thu.
- Chưa có bằng chứng phê duyệt khôi phục trợ lý. Kết quả Day 13 thuộc tình huống mô phỏng, không thay thế kết luận CHUA_CHO_CHAY của Day 12.
