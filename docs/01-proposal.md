# FlowDesk | Trợ lý AI cho người quản lý dịch vụ nội bộ

Bản nháp v0.1 · Chờ review · Đề xuất thử nghiệm trong 14 ngày

## Quyết định của người quản lý

Một nhân viên báo lỗi máy tính lúc tám giờ sáng. Đến hai giờ chiều, máy hoạt động trở lại. Bộ phận IT đã giữ đúng lời hẹn xử lý trong tám tiếng. Người quản lý đang cân nhắc rút thời hạn xuống bốn tiếng. Nếu áp dụng mốc ấy cho tháng vừa qua, bao nhiêu yêu cầu sẽ bị tính là trễ?

Thời hạn xử lý đã cam kết là một phần của thỏa thuận mức dịch vụ (SLA). Trước khi đổi lời hẹn, người quản lý có thể xem lại một kỳ đã qua để biết những yêu cầu nào sẽ bị tính là trễ theo mốc mới.

### Một lần thử trước khi cam kết

Trong buổi trình diễn dự kiến, người quản lý cho FlowDesk phát lại nhật ký, xem mỗi phòng còn bao nhiêu yêu cầu và mở một yêu cầu IT có cảnh báo. Màn hình ghi rõ thời điểm dự báo để người xem biết lúc ấy hệ thống đã có những thông tin gì.

Tiếp theo, người quản lý mở lịch sử đã chốt và thử mốc bốn giờ. Trong ví dụ minh họa, năm yêu cầu đã giải quyết, một yêu cầu còn mở. Tỷ lệ đúng hạn của năm yêu cầu đã xong giảm từ **80% xuống 40%**. Copilot dẫn lại hai yêu cầu mất sáu và tám tiếng để người quản lý kiểm tra trước khi quyết định.

### Giá trị cần kiểm chứng

Một bảng tính Excel cũng tính được hai tỷ lệ. Khi mở hồ sơ ngay từ bảng so sánh, liệu người quản lý có kiểm tra được mẫu số và phát hiện dữ liệu thiếu nhanh hơn? Dự án chưa đo được thời gian hay chi phí tiết kiệm. Khả năng khách hàng sẵn sàng trả phí vẫn là giả thuyết.

### Ba điểm xin ý kiến

1. Lấy thời điểm giải quyết và tính liên tục cả ngày có phù hợp với mục đích minh họa?
2. Nên ưu tiên tránh bỏ sót việc có nguy cơ trễ hay giảm số lần báo nhầm?
3. Có thể dành 98 giờ cho một người và chốt tính năng vào cuối ngày thứ mười?

Xem [lời mở đầu buổi review](00-mentor-review.md) và [quy tắc nghiệm thu](02-prd.md#quy-tắc-tính).

## Nhu cầu và các công cụ gần nhất

Nhật ký sự cố công khai cho thấy một yêu cầu có thể xuất hiện trên nhiều dòng. Đếm dòng như đếm yêu cầu sẽ làm những hồ sơ có nhiều lần cập nhật chi phối báo cáo. Các nhà cung cấp đã có công cụ theo dõi và phân tích SLA. Hai quan sát này cho thấy bài toán kỹ thuật có cơ sở. Tần suất người quản lý thực sự cần so sánh hai thời hạn vẫn là câu hỏi mở.

### Đối chiếu tài liệu nhà cung cấp

Các liên kết trong bảng dẫn đến chức năng được mô tả tại nguồn, truy cập ngày 22/12/2026. Chưa thử trực tiếp trên tài khoản thương mại.

| Sản phẩm và nguồn | Chức năng có thể đối chiếu |
| --- | --- |
| [Atlassian, Jira Service Management Cloud](https://support.atlassian.com/jira-service-management-cloud/docs/create-an-sla) | Chức năng gốc cho phép sửa cấu hình SLA. Tài liệu phân biệt cách xử lý chu kỳ đang chạy với chu kỳ đã hoàn tất. |
| [ServiceNow, SLA Timeline](https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_ScriptIncludesIWithSLATimeline.html) | Thành phần của nền tảng phát lại lịch sử tác vụ và có thể mô phỏng cách xử lý một định nghĩa SLA mà không tạo bản ghi SLA cho tác vụ. |
| [ManageEngine, ServiceDesk Plus On-Demand](https://download.manageengine.com/products/service-desk/quick-start-guide-servicedesk-plus-on-demand.pdf#page=13) | Cấu hình gốc đặt thời hạn giải quyết cho yêu cầu phù hợp và quy định chuyển cấp khi quá hạn. |
| [Appfire, Time to SLA](https://marketplace.atlassian.com/apps/1211843/time-to-sla) | Tiện ích cài thêm cho Jira hỗ trợ bảng theo dõi, thông báo và báo cáo theo bộ lọc. |
| [Apromore, Simulate process](https://documentation.apromore.org/simulation/simulateprocess.html) | Nền tảng phân tích quy trình cho phép đổi tham số của mô hình, sinh nhật ký mô phỏng rồi so sánh hai kịch bản. |

ServiceNow gần nhất ở thao tác phát lại. Với FlowDesk, câu hỏi hẹp hơn là hai ngưỡng cho kết quả khác nhau ở hồ sơ nào khi giữ nguyên thời gian xử lý. Chưa xác minh mức độ tương đương của cả chuỗi thao tác trên từng sản phẩm.

### Cách kiểm chứng nhu cầu

Đề nghị người quản lý kể lần gần nhất họ đổi thời hạn, ai kiểm tra báo cáo và ai phê duyệt. Sau đó cho họ làm cùng bài đối chiếu bằng bảng tính và bản thử, đảo thứ tự giữa những người tham gia. Ghi thời gian, số hồ sơ xác định sai và cách giải thích mẫu số. Hỏi người có quyền chi ngân sách về điều kiện họ sẽ trả phí. Đây là kế hoạch khảo sát.

## Hai cách đọc cùng một lịch sử

Khi chạy lại nhật ký, đồng hồ mô phỏng dừng được ở giữa ca để xem công việc còn mở. Khi so sánh, hệ thống đọc một phiên bản dữ liệu cố định đến hết kỳ. Dừng đồng hồ sớm không làm thay đổi mẫu số của kỳ đó.

### Ví dụ minh họa cho phòng IT

Mỗi dòng là một yêu cầu. Tính thời gian liên tục 24/7, kể cả lúc chờ. Yêu cầu hoàn tất đúng mốc vẫn đạt. Chỉ xét yêu cầu đã giải quyết có đủ mốc thời gian hợp lệ.

| Yêu cầu | Thời gian | 8 giờ | 4 giờ | Kết quả |
| --- | --- | --- | --- | --- |
| IT-001 | 2 giờ | Đạt | Đạt | Giữ nguyên |
| IT-002 | 4 giờ | Đạt | Đạt | Đúng mốc mới |
| IT-003 | 6 giờ | Đạt | Trễ | Đổi kết quả |
| IT-004 | 8 giờ | Đạt | Trễ | Đổi kết quả |
| IT-005 | 9 giờ | Trễ | Trễ | Giữ nguyên |
| IT-006 | Đang xử lý | Loại | Loại | Chưa giải quyết |

Trong năm yêu cầu đủ điều kiện, số đạt giảm từ 4/5 xuống 2/5. Lấy tỷ lệ mới trừ tỷ lệ cũ được **âm 40 điểm phần trăm**. Một hồ sơ bị loại vì còn mở, không có hồ sơ sai thời gian. Khi không có hồ sơ đủ điều kiện, màn hình báo thiếu dữ liệu và để trống các tỷ lệ.

Hai kết quả thay đổi vì cách chấm thay đổi. Ví dụ chưa cho biết nhân viên sẽ làm nhanh hơn bao nhiêu hoặc cần thêm bao nhiêu người.

### Dữ liệu cho bản trình diễn

Nguồn IT là nhật ký ServiceNow đã ẩn danh, gồm 141.712 sự kiện thuộc 24.918 sự cố. Tệp thiếu nội dung văn bản. Quy ước 24/7 do dự án đặt ra. Dữ liệu nhân sự và hành chính do dự án tạo và gắn nhãn giả lập. Sáu dòng trên chỉ dùng để kiểm tra phép tính. Phần trình diễn cảnh báo sẽ dùng một kỳ dữ liệu IT công khai và ghi rõ kết quả của kỳ đó. [Amaral, Fantinato và Peres, UCI, CC BY 4.0, truy cập 22/12/2026](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log).

Khi khảo sát tệp, có 3.141 dòng ghi dấu hỏi ở trường thời điểm giải quyết. Cần gom theo mã sự cố trước khi xác định hồ sơ bị loại. Xem [kiểm tra dữ liệu](03-architecture.md#dữ-liệu-và-nguồn-gốc).

## Kiến trúc đề xuất trên một máy

Một ứng dụng chia theo mô-đun xử lý yêu cầu của người quản lý. Tiến trình nền đọc nhật ký và phát sự kiện theo đồng hồ mô phỏng. Hai tiến trình dùng chung quy tắc nghiệp vụ để tránh khác biệt giữa báo cáo và phép thử.

```mermaid
flowchart LR
  M["Manager"] <-->|"REST và WebSocket"| A["FlowDesk"]
  A --> C["Copilot · Chỉ đọc"]
  A --> P["So sánh 8 giờ và 4 giờ"]
  A --> D[("PostgreSQL · Trạng thái")]
  P --> H[("Iceberg · Lịch sử đã chốt")]
  R["Bộ phát lại"] -->|đọc| H
  R --> K["Kafka"]
  K --> W["Worker · Dự báo IT"]
  W --> D
  classDef main fill:#173655,stroke:#173655,color:#fff
  classDef data fill:#DDF5EF,stroke:#148578,color:#124741
  classDef focus fill:#FFF2D8,stroke:#B07B28,color:#684613
  class A,M main
  class D,H data
  class P focus
```

### Đường đi của một cảnh báo

Worker cập nhật hồ sơ theo sự kiện. Mô hình học máy ước lượng nguy cơ vượt tám giờ khi có đủ thông tin đầu vào. Sau khi ghi xong, ứng dụng báo cho trình duyệt tải số liệu mới. Nếu mất kết nối, trình duyệt đọc lại trạng thái đã lưu.

### Đường đi của một lời giải thích

Bộ quy tắc tính cả hai tỷ lệ trên cùng phiên bản Iceberg. Danh mục Iceberg lưu tham chiếu đến dữ liệu trong kho đối tượng. Copilot chỉ gọi công cụ đọc đã kiểm tra quyền. Mỗi số trong câu trả lời phải khớp với kết quả lưu của lần so sánh. Nếu mô hình ngôn ngữ ngừng phản hồi, người quản lý vẫn có thể đọc bảng.

Kafka và Iceberg làm tăng công vận hành trên một máy. Ngay từ đầu, cần thử đọc lại đúng phiên bản và khôi phục dữ liệu sau lỗi ghi. Xem [sơ đồ và quyết định kỹ thuật](03-architecture.md).

## Phạm vi và tiêu chí thành công

Bản thử nghiệm tối thiểu (MVP) mô phỏng một tổ chức với IT, nhân sự và hành chính. Employee gửi yêu cầu, Service Staff xử lý, Manager theo dõi và Admin đại diện cho quản trị. Chỉ Manager cần đăng nhập để trình diễn. Cả ba phòng dùng chung một quy trình.

Phần mềm cung cấp dưới dạng dịch vụ cho doanh nghiệp là hướng dài hạn. Trong 14 ngày, dữ liệu chỉ chạy trên một máy. Mọi thay đổi thời hạn chỉ có hiệu lực trong phép so sánh.

### Kế hoạch cho một người

| Ngày | Kết quả cần kiểm tra trước khi đi tiếp |
| --- | --- |
| D01 đến D02 | Chốt cách tính, kiểm tra dữ liệu và thử đọc một phiên bản lịch sử. |
| D03 đến D06 | Phát sự kiện, dựng lại trạng thái và đối chiếu đúng từng dòng của ví dụ. |
| D07 đến D10 | Đánh giá dự báo IT, nối Copilot và hoàn thiện luồng Manager. Chốt tính năng cuối D10. |
| D11 đến D14 | Thử lỗi, đánh giá, sửa sai lệch, viết hướng dẫn và diễn tập từ đầu. Dành thời gian dự phòng. |

### Điều kiện để trình diễn

Người quản lý phải chỉ ra được hai hồ sơ đổi kết quả và giải thích được vì sao IT-006 bị loại. Chạy lại cùng dữ liệu phải cho cùng kết quả. Dự báo chỉ dùng thông tin đã có tại thời điểm chấm. Câu trả lời phải có bằng chứng và mọi yêu cầu ghi qua AI đều bị từ chối. Các điều kiện này đang chờ kiểm thử.

### Rủi ro cần xử lý sớm

Nếu nhật ký chứa kết quả cuối ngay ở dòng đầu, mô hình có thể đạt điểm cao nhờ đọc trước đáp án. Vì vậy, cần khóa danh sách trường đầu vào ngay khi kiểm tra dữ liệu. Nếu tích hợp hạ tầng chiếm quá nhiều thời gian, ưu tiên bỏ tùy chỉnh tốc độ và biểu đồ phụ. Khi phần bắt buộc vẫn vượt quỹ giờ, cần chốt lại thời lượng với mentor.

Xem [kế hoạch 14 ngày](04-implementation-plan.md), [tiêu chí trình diễn](05-test-and-ai-evaluation.md#điều-kiện-trình-diễn) và [hướng dẫn triển khai dự kiến](06-deployment.md).
