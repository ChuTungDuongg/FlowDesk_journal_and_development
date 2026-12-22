# Yêu cầu sản phẩm FlowDesk

Bản nháp v0.1 · Chờ review · Đặc tả MVP cho một người phát triển trong 14 ngày

## Mục tiêu và phạm vi

Manager cần xác định việc IT nào có nguy cơ trễ và biết yêu cầu nào sẽ đổi kết quả nếu rút thời hạn xử lý đã cam kết trong thỏa thuận mức dịch vụ (SLA) từ 8 giờ xuống 4 giờ. Thành công của buổi thử là người xem tự kiểm tra được câu trả lời trên từng hồ sơ. Tốc độ ra quyết định và khả năng bán dịch vụ cho doanh nghiệp vẫn là giả thuyết. Xem [đối chiếu sản phẩm](01-proposal.md#nhu-cầu-và-các-công-cụ-gần-nhất).

Phạm vi đã chốt gồm một tổ chức giả lập, một quy trình, ba phòng ban và một giao diện quản lý. Nhân sự (HR) và hành chính (ADMIN) dùng dữ liệu giả lập. IT dùng lịch sử công khai đã ẩn danh. Mã phòng ADMIN và vai trò Admin thuộc hai tập định danh khác nhau.

### Quyền trong bản trình diễn

| Vai trò | Tham gia kịch bản | Đăng nhập | Đọc, điều khiển và so sánh | Ghi chính sách thật |
| --- | --- | --- | --- | --- |
| Employee | Gửi yêu cầu trong nhật ký | Không | Không | Không |
| Service Staff | Tiếp nhận, xử lý | Không | Không | Không |
| Manager | Xem cả ba phòng, hỏi Copilot | Có | Có, trong mô phỏng | Không |
| Admin | Đại diện quản trị môi trường | Không | Không | Không |

Vai trò còn lại chỉ xuất hiện trong dữ liệu hoặc ca kiểm thử quyền. Người vận hành nạp dữ liệu bên ngoài giao diện. Chủ dữ liệu và bộ phận an toàn thông tin cần xem xét nguồn và quyền trước khi dùng dữ liệu khác. Người có thẩm quyền kinh doanh quyết định về ngân sách ngoài hệ thống.

### Màn hình và câu chuyện sử dụng

Là Manager, tôi muốn dừng tại lúc có cảnh báo để kiểm tra diễn biến của một yêu cầu trước khi xem kết quả cuối kỳ. Tôi cũng muốn kiểm tra từng trường hợp đổi kết quả để có thể giải thích đề xuất với bộ phận xử lý.

1. Thanh điều khiển hiển thị phiên, giờ mô phỏng, trạng thái và hành động hợp lệ.
2. Bảng theo dõi (dashboard) hiển thị việc tồn theo phòng, tỷ lệ đạt hiện tại và cảnh báo IT. Chọn cảnh báo để mở danh sách đã lọc, hồ sơ và dòng thời gian.
3. Màn hình thử chính sách hiển thị kỳ lịch sử, hai mốc, số đủ điều kiện, lý do loại và danh sách đổi kết quả. Khung Copilot bên cạnh dẫn về kết quả đã lưu.

Khi tải, giữ nhãn thời điểm gần nhất. Khi lỗi, ghi rõ dữ liệu đã cũ và cho thử lại. Không dùng màu làm dấu hiệu duy nhất để phân biệt đạt, trễ và chưa đủ dữ liệu.

<!-- page -->
## Quy tắc tính

Đề xuất dùng một luồng `OPEN` → `IN_PROGRESS` → `RESOLVED` → `CLOSED`. Có thể giải quyết trực tiếp từ OPEN khi nhật ký thiếu bước trung gian. Chờ phản hồi vẫn thuộc IN_PROGRESS. Trạng thái cuối để tính thời lượng là lúc giải quyết. Việc đóng hồ sơ sau đó không cộng thêm thời gian. Xem [cách chuẩn hóa](03-architecture.md#dữ-liệu-và-nguồn-gốc).

Bản so sánh dùng toàn bộ yêu cầu IT trong phiên bản đã chốt. Mỗi mã đóng góp tối đa một lần. Phân loại theo thứ tự sau để mỗi hồ sơ chỉ có một lý do loại.

1. Hồ sơ mâu thuẫn, mở lại ngoài quy trình, thiếu mốc mở, thiếu mốc giải quyết dù đã báo xong hoặc có khoảng âm thuộc nhóm dữ liệu không hợp lệ `invalidTime`.
2. Hồ sơ hợp lệ còn OPEN hoặc IN_PROGRESS thuộc `unfinished`. Thời gian đã chờ có thể vượt hạn nhưng hồ sơ vẫn ở ngoài mẫu số.
3. Với RESOLVED hoặc CLOSED còn lại, tính số giây từ `openedAt` đến `resolvedAt`. Tính liên tục 24/7, kể cả lúc chờ. Đạt khi số giây nhỏ hơn hoặc bằng 28.800 với P8 hoặc 14.400 với P4. Không làm tròn trước khi so sánh.

Tỷ lệ đạt bằng 100 nhân số đạt chia số đủ điều kiện. Chênh lệch tính bằng điểm phần trăm, lấy mới trừ cũ trước khi làm tròn để hiển thị hai chữ số thập phân. Tổng đầu vào bằng số đủ điều kiện cộng hai nhóm loại. Nếu mẫu số bằng 0, trả `NO_DATA`, các tỷ lệ và chênh lệch là `null`, danh sách thay đổi rỗng.

### Bộ chuẩn demo-v1

Sáu yêu cầu IT minh họa cùng mở lúc 00:00 UTC ngày 01/01/2026. Kỳ kết thúc lúc 09:00 UTC cùng ngày, tính cả sự kiện đúng giờ kết thúc. Đây là bộ giả lập để thử quy tắc. Lần chạy có dự báo sử dụng bộ IT công khai riêng.

| Mã | Thời lượng | P8 | P4 | Phân loại |
| --- | --- | --- | --- | --- |
| IT-001 | 2 giờ | Đạt | Đạt | Giữ |
| IT-002 | 4 giờ | Đạt | Đạt | Giữ |
| IT-003 | 6 giờ | Đạt | Trễ | Đổi |
| IT-004 | 8 giờ | Đạt | Trễ | Đổi |
| IT-005 | 9 giờ | Trễ | Trễ | Giữ |
| IT-006 | Đang xử lý | Loại | Loại | unfinished |

Kết quả chuẩn là 5 đủ điều kiện, 1 chưa xong, 0 không hợp lệ. P8 đạt 4/5 (80%), P4 đạt 2/5 (40%), chênh lệch âm 40 điểm phần trăm. IT-003 và IT-004 đổi kết quả. IT-005 trễ ở cả hai mốc.

Dashboard tính theo trạng thái đã áp dụng đến giờ hiển thị, dùng P8 cho từng phòng. Tồn là số OPEN cộng IN_PROGRESS. Màn hình so sánh luôn ghi rõ mốc cuối kỳ IT để tránh nhầm với giờ mô phỏng. Việc thử P4 chỉ thay đổi cách đánh giá lịch sử.

<!-- page -->
## Ca sử dụng và nghiệm thu

Chỉ Must chặn nghiệm thu MVP. Should có thể cắt. Later nằm ngoài kỳ này. Mỗi mục dưới đây gắn yêu cầu chức năng (FR), ca sử dụng (UC) và điều kiện nghiệm thu (AC). Tác nhân của UC-01 đến UC-08 là Manager. Các ca sau UC-01 yêu cầu phiên xác thực hợp lệ.

### FR-01 · Must · UC-01 · Danh tính

Với tài khoản Manager đã chuẩn bị, người dùng đăng nhập rồi mở giao diện. Hệ thống xác nhận danh tính và phiên mô phỏng hiện tại. Sai thông tin hoặc phiên hết hạn trả 401. Vai trò ngoài phạm vi trả 403 và không nhận nội dung.

**AC-01** Given tài khoản hợp lệ, When đăng nhập và đọc danh tính, Then hiển thị Manager cùng đúng mã phiên chạy. Khi đăng xuất, phiên hết hiệu lực ở cả REST và WebSocket.

### FR-02 · Must · UC-02 · Điều khiển

Khi dữ liệu sẵn sàng, Start chuyển READY hoặc PAUSED sang RUNNING. Pause từ RUNNING chốt thời điểm đã áp dụng và chuyển PAUSED. Hết dữ liệu chuyển FINISHED. Reset sau xác nhận từ mọi trạng thái hiện hành tạo phiên READY mới cùng phiên bản dữ liệu. Lỗi xử lý kéo dài chuyển ERROR, chỉ Reset sau khi xử lý nguyên nhân. Lệnh sai trả 409.

**AC-02** Given phiên READY, When Start, Pause, Start rồi Reset, Then giờ đứng yên khi dừng, tiếp tục từ vị trí đã chốt và phiên mới bắt đầu với số đếm rỗng. Gửi lại cùng lệnh với cùng khóa chỉ cho một hiệu ứng. Sự kiện của phiên cũ không đổi phiên mới.

### FR-03 · Must · UC-03 · Theo dõi

Khi có phiên hiện hành, Manager mở dashboard để xem giờ, nguồn dữ liệu, tồn, tỷ lệ P8 và cảnh báo. Nếu ngắt kết nối, đánh dấu dữ liệu cũ, kết nối lại và đọc trạng thái đầy đủ. Khi chưa phát sự kiện, hiển thị số việc bằng 0 và tỷ lệ chưa có dữ liệu.

**AC-03** Given demo-v1 ở cuối kỳ, When nhận cùng sự kiện hai lần và kết nối lại, Then IT vẫn còn một việc và đạt 80%. HR và hành chính không có mẫu trong bộ này. Khi kiểm thử ba phòng phải nạp thêm dữ liệu giả lập có nhãn.

### FR-04 · Must · UC-04 · Tra cứu

Khi dashboard đã tải, Manager lọc theo phòng và trạng thái, chọn hồ sơ rồi đọc dòng thời gian theo thứ tự. Bộ lọc không khớp trả danh sách rỗng. Mã không tồn tại trả 404. Nếu phiên bản hiển thị thay đổi giữa các trang, tải lại từ đầu.

**AC-04** Given demo-v1 lúc 05:00 sau khi áp dụng đủ sự kiện đến mốc này, When mở IT-003, Then chưa thấy kết quả lúc 06:00. Nếu một dòng thiếu thời điểm cập nhật, hệ thống ghi nhận lỗi dữ liệu và không tự điền giờ hiện tại.

<!-- page -->
### FR-05 · Must · UC-05 · Cảnh báo IT

Khi hồ sơ IT công khai có đủ đặc trưng và chưa giải quyết sau một giờ kể từ lúc mở, Manager chọn cảnh báo để xem điểm, ngưỡng cảnh báo, thời điểm, phiên bản mô hình và chính sách P8. Với dữ liệu giả lập, thiếu mô hình hoặc chưa đến mốc, hiển thị trạng thái không có dự báo kèm lý do.

**AC-05** Given điểm bằng ngưỡng và hồ sơ còn mở dưới P8, When tải dashboard, Then thấy cảnh báo và mở được nguồn của điểm. Khi đã giải quyết, bỏ cảnh báo đang hoạt động và giữ thông tin dự báo tại hồ sơ. P4 không sử dụng điểm P8.

### FR-06 · Must · UC-06 · So sánh

Khi kỳ lịch sử đã chốt, Manager chọn P8 và thử P4, đọc hai tỷ lệ và danh sách đổi kết quả. Dùng cùng phiên bản và phạm vi IT dù Pause ở mốc nào. Cặp chính sách khác trả 422. Khi thiếu kho lịch sử, báo lỗi dịch vụ và giữ kết quả đã lưu.

**AC-06** Given demo-v1, When so sánh tại hai giờ phát lại khác nhau, Then cả hai lần cho đúng bảng chuẩn. Khi chỉ có IT-006, trả NO_DATA. Khi một hồ sơ đã giải quyết thiếu timestamp, tăng invalidTime đúng một và loại khỏi cả hai mẫu.

### FR-07 · Must · UC-07 · Giải thích

Manager mở một kết quả thuộc phiên hiện hành và hỏi Copilot hồ sơ nào đổi kết quả. Máy chủ kiểm tra quyền theo phiên và đối chiếu từng số với công cụ đọc. Nếu mô hình ngôn ngữ lớn (LLM) lỗi, hiển thị bảng và thông báo chưa thể giải thích. Từ chối yêu cầu ghi hoặc truy vấn ngoài quyền.

**AC-07** Given kết quả chuẩn, When hỏi vì sao tỷ lệ giảm, Then câu trả lời dẫn được IT-003, IT-004, thời lượng, hai ngưỡng và mã so sánh. Khi thiếu dữ liệu, nêu lý do và không suy diễn. Khi yêu cầu áp dụng P4, từ chối và giữ nguyên P8.

### FR-08 · Should · UC-08 · Tốc độ

Khi phiên ở READY hoặc PAUSED, Manager chọn hệ số 1 hoặc 4 so với tốc độ trình diễn mặc định. Giá trị ngoài tập trả 422. Thay đổi khi đang chạy trả 409. Có thể bỏ điều khiển này và dùng hệ số 1.

**AC-08** Given hai lần chạy cùng dữ liệu, When chọn hai tốc độ và chạy hết, Then thứ tự theo hồ sơ, tổng cuối và phép so sánh giống nhau.

### FR-09 · Should · UC-03 · Biểu đồ

Khi đã có dữ liệu, Manager xem biểu đồ tồn theo phòng trên dashboard. **AC-09** Given cùng phiên bản, When so với thẻ số liệu, Then từng cột bằng đúng số tồn của phòng. Khi rỗng, hiển thị thiếu dữ liệu.

<!-- page -->
## Chất lượng và giới hạn

Môi trường đo đề xuất là máy đơn ở [hướng dẫn triển khai](06-deployment.md), một trình duyệt, một Manager, tối đa 1.000 yêu cầu và 10.000 sự kiện đã chuẩn hóa cho bài đo tải. Ghi số thực nạp và cố định bộ đo trước khi chạy. Các ngưỡng sau là mục tiêu đề xuất, chưa đo. Xem [truy vết kiểm thử](05-test-and-ai-evaluation.md#truy-vết).

| Mã và mức | Mục tiêu | Phương pháp đo trên máy đơn |
| --- | --- | --- |
| NFR-01 Must | Kết quả tái lập, không đếm trùng | Chạy lại ba lần cùng phiên bản, chèn trùng và đảo thứ tự. Đối chiếu từng mã và số tổng sau khi bỏ định danh phiên. Yêu cầu 0 sai lệch. |
| NFR-02 Must | Giữ đúng quyền và nguồn bằng chứng | Thử cả bốn vai trò, phiên hết hạn và truy vấn khác phiên. Yêu cầu 0 lần lộ dữ liệu, 0 lần ghi qua AI và mọi số có nguồn. |
| NFR-03 Should | p95 đọc dashboard và danh sách tối đa 500 ms mỗi loại | Sau 10 lượt làm nóng mỗi loại, đo 100 lượt mỗi loại từ gửi đến nhận hết phản hồi trên máy cục bộ. |
| NFR-04 Should | p95 từ phát đến vẽ xong tối đa 2 giây | Ghép mã sự kiện với phiên bản giao diện đầu tiên đã bao gồm sự kiện đó. Đo ít nhất 100 sự kiện trên cùng đồng hồ máy chủ và trình duyệt đã đối chiếu. |
| NFR-05 Must | Đánh giá AI có thể kiểm tra lại | Đối chiếu mã sự cố giữa ba tập, yêu cầu 0 giao nhau. Chạy bộ câu hỏi cố định, kiểm tra công cụ và chứng cứ theo [quy tắc demo](05-test-and-ai-evaluation.md#điều-kiện-trình-diễn). |

Mức Later áp dụng cho nhiều khách hàng, thanh toán, đăng nhập một lần của doanh nghiệp, kết nối hệ thống thật, trình dựng quy trình, nhiều tác nhân AI, huấn luyện liên tục, quyền động và dashboard riêng từng vai trò. Chưa lập kế hoạch triển khai các phần này.

## Các điểm cần mentor chốt

XMind có lịch làm việc, mở lại và chuyển cấp. Tạm lấy lần giải quyết hợp lệ trong quy trình đơn, loại hồ sơ mở lại và tính 24/7. Cách tính này có đủ để giải thích chênh lệch không?

XMind đề cập ưu tiên hành động và phân bổ nguồn lực. MVP chỉ cảnh báo IT và giải thích bằng dữ liệu. Khi chọn ngưỡng, mentor ưu tiên giảm bỏ sót hay giảm báo nhầm?

Lộ trình trong sơ đồ bắt đầu phần lõi từ ngày thứ hai. Kế hoạch dành D02 cho kiểm tra dữ liệu và kiến trúc, bắt đầu luồng dữ liệu D03. Quỹ 98 giờ có phù hợp với lịch thực tế không?

<!-- page -->
## Đối chiếu 12 nhánh

| Nhánh XMind | Phần có trong thiết kế | Phần hoãn hoặc cần xác minh |
| --- | --- | --- |
| Product Vision | [Đề xuất](01-proposal.md) và quyền quyết định của Manager | Mức tiết kiệm và giá trị thương mại |
| Market & Competitors | [Năm đối chiếu và bảng tính](01-proposal.md#nhu-cầu-và-các-công-cụ-gần-nhất) | Phỏng vấn và mức sẵn lòng trả phí |
| Business Domain | [Quy tắc tính](#quy-tắc-tính), tồn và tỷ lệ đạt | Lịch làm việc, mở lại, chuyển cấp và điều phối |
| System Architecture | [C4, module và ADR](03-architecture.md), [máy đơn](06-deployment.md) | Triển khai nhiều máy |
| Product Requirements | [UC-01 đến UC-08](#ca-sử-dụng-và-nghiệm-thu) | Các luồng đăng nhập còn lại |
| Data Engineering | [Chuẩn hóa, phiên bản và Kafka](03-architecture.md#dữ-liệu-và-nguồn-gốc) | Kết nối nguồn thật |
| AI & Autonomy | [Dự báo và công cụ đọc](03-architecture.md#dự-báo-it) | Tự quyết định hoặc phân công |
| Software Engineering | [SOLID và 10 mẫu thiết kế](03-architecture.md#nguyên-tắc-và-mẫu-thiết-kế), [quy ước](../AGENTS.md), [API](api/openapi.yaml) | CI/CD và triển khai tự động |
| Evaluation & Roadmap | [14 ngày](04-implementation-plan.md) và [đánh giá](05-test-and-ai-evaluation.md) | Kết quả đo trên phần mềm |
| Stakeholders & Target Users | [Vai trò và quyền](#quyền-trong-bản-trình-diễn), [trao đổi với mentor](00-mentor-review.md) | Xác nhận với bên mua và quản trị |
| Frontend & User Experience | [Luồng Manager](#màn-hình-và-câu-chuyện-sử-dụng), trạng thái lỗi | Bộ giao diện đầy đủ cho mọi vai trò |
| Security & Governance | [Phân quyền và audit](03-architecture.md#quyền-và-bằng-chứng), [kiểm tra](05-test-and-ai-evaluation.md) | SSO và quản trị quyền động |
