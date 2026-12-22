# Kiến trúc FlowDesk

Bản nháp v0.1 · Chờ review · Các lựa chọn kỹ thuật dưới đây là đề xuất.

## Tổng thể và ràng buộc

```mermaid
flowchart LR
  S["Nhật ký IT<br/>và dữ liệu giả lập"] --> H[("Iceberg")]
  H --> R["Phát lại"]
  R --> K["Kafka"]
  K --> W["Worker"]
  W --> D[("PostgreSQL")]
  H --> P["Đối chiếu SLA"]
  P --> D
  D --> A["API"]
  A --> M["Manager"]
  classDef lake fill:#DDF5EF,stroke:#148578,color:#124741
  classDef lead fill:#183858,stroke:#183858,color:#ffffff
  class H,D lake
  class M lead
```

Hai đường đọc cùng một lịch sử. Nhánh trên cập nhật dần trạng thái vận hành. Nhánh đối chiếu đọc trọn kỳ IT và ghi kết quả riêng. Mũi tên biểu thị dòng dữ liệu. Một máy chạy một tổ chức giả lập và chỉ có một lần phát lại hiện hành.

### C4 Context

```mermaid
flowchart LR
  M(["Manager<br/>Người quyết định"]) <-->|"Hỏi và kiểm tra"| F["FlowDesk<br/>Hệ thống mô phỏng"]
  U["UCI<br/>Tệp IT ẩn danh"] -->|"Nhập theo lô"| F
  F <-->|"Ngữ cảnh giới hạn"| L["Nhà cung cấp LLM"]
  classDef main fill:#153752,stroke:#153752,color:#fff
  classDef outer fill:#FFF2D8,stroke:#B07B28,color:#684613
  class F main
  class U,L outer
```

Hình tròn hai đầu chỉ người dùng. Ô xanh đậm là hệ thống cần thiết kế, ô vàng là nguồn hoặc dịch vụ bên ngoài. Nhân sự và hành chính do dự án mô phỏng. LLM chỉ nhận ngữ cảnh đã lọc.

### Quyết định kiến trúc (ADR)

- ADR-01. Một người bảo trì cả API và tiến trình nền nên dùng một ứng dụng chia mô-đun (modular monolith), hai tiến trình dùng chung mã miền. Tách dịch vụ theo phòng sẽ tăng số giao thức và bản triển khai. Đổi lại, mỗi lần đổi quy tắc cần phát hành đồng bộ.
- ADR-02. Giữ Kafka để kiểm tra phát lặp và phục hồi. Hàng đợi trong bộ nhớ đơn giản hơn nhưng mất bản tin khi tiến trình dừng. Một phân vùng đủ cho kịch bản này, với chi phí chờ theo thứ tự.
- ADR-03. Dùng Iceberg để cố định đầu vào và PostgreSQL để đọc nhanh trạng thái. Chỉ dùng PostgreSQL sẽ giảm công cấu hình nhưng không kiểm tra được đường đọc phiên bản Iceberg trong định hướng sản phẩm. Bù lại phải đối soát hai kho trước khi công bố dữ liệu.
- ADR-04. Dùng quy tắc xác định để chấm SLA. Học máy chỉ ước lượng rủi ro và LLM chỉ diễn đạt bằng chứng. Nếu dùng LLM tự tính, khó bảo đảm cùng mẫu số qua nhiều lần hỏi.

<!-- page -->
## C4 Container và triển khai

```mermaid
flowchart TB
  B(["Trình duyệt Manager"])
  subgraph HOST["Một máy · Docker Compose"]
    A["Web và API"]
    W["Worker<br/>Nhập, phát, nhận, dự báo"]
    K[("Kafka")]
    P[("PostgreSQL<br/>Ứng dụng")]
    C[("SQL Catalog<br/>PostgreSQL")]
    O[("Kho đối tượng<br/>Tệp Iceberg")]
    A <-->|"Trạng thái"| P
    W <-->|"Giao dịch"| P
    W <-->|"Sự kiện"| K
    A --> C
    A --> O
    W --> C
    W --> O
  end
  B <-->|"REST và WebSocket"| A
  A <-->|"HTTPS"| L["LLM"]
  classDef db fill:#DDF5EF,stroke:#148578,color:#124741
  classDef app fill:#173655,stroke:#173655,color:#fff
  class A,W app
  class P,C,O,K db
  style HOST fill:#F4F8FC,stroke:#9CB3C6
```

Ô xanh đậm là tiến trình ứng dụng. Hình trụ là nơi lưu dữ liệu hoặc truyền sự kiện. Catalog và dữ liệu nghiệp vụ nằm ở hai schema có quyền riêng trong cùng PostgreSQL. Trình duyệt và LLM nằm ngoài Compose. Chỉ API và worker đọc Iceberg.

### Chi phí tích hợp

Đề xuất Python và FastAPI để dùng chung kiểu dữ liệu với worker và thư viện học máy, phục vụ trang web cùng nguồn với API. Cần chuyển thao tác đọc tệp chậm khỏi vòng lặp xử lý kết nối và kiểm thử quản lý phiên. REST trả ảnh trạng thái và kết quả. WebSocket chỉ báo thay đổi nên trình duyệt phải đọc lại qua REST. [FastAPI, Features, truy cập 22/12/2026](https://fastapi.tiangolo.com/features/).

Đề xuất PyIceberg với SQL Catalog và kho tương thích S3. Catalog tìm metadata, kho đối tượng giữ tệp dữ liệu và metadata. Phải đồng bộ địa chỉ, quyền, thư viện đọc tệp và thời hạn giữ snapshot. Dùng Compose để khởi động cùng cấu hình, đổi lại phải quản lý bộ nhớ và thứ tự sẵn sàng. [PyIceberg, Configuration, truy cập 22/12/2026](https://py.iceberg.apache.org/configuration/) và [hướng dẫn triển khai](06-deployment.md).

<!-- page -->
## Mô-đun và quyền sở hữu

```mermaid
flowchart TB
  A["API và worker"] --> I["Identity<br/>Danh tính và phiên"]
  A --> S["Simulation<br/>Đồng hồ và lần chạy"]
  A --> C["Copilot<br/>Câu hỏi và dẫn chứng"]
  S --> R["Requests<br/>Hồ sơ và sự kiện"]
  C --> O["Intelligence<br/>Dự báo và dashboard"]
  C --> P["Policy<br/>Quy tắc và so sánh"]
  O --> R
  O --> P
  P --> H[("Lịch sử đã chốt")]
  S --> H
  classDef dark fill:#173655,stroke:#173655,color:#fff
  classDef gold fill:#fff2d8,stroke:#bd8c43,color:#624312
  class A dark
  class C gold
```

Mũi tên chỉ lời gọi đồng bộ qua giao diện mô-đun. API và worker điều phối ca sử dụng, còn lớp miền xử lý quy tắc thuần. Bộ chuyển đổi ở lớp hạ tầng thực hiện truy vấn hoặc gọi dịch vụ. Kafka vận chuyển sự kiện giữa bộ phát và bộ nhận trong worker.

| Mô-đun | Dữ liệu được phép ghi | Ranh giới đọc |
| --- | --- | --- |
| Identity | Tài khoản mẫu, phiên, nhật ký truy cập | Xác thực từng yêu cầu và kết nối |
| Simulation | Phiên bản dữ liệu, manifest, lần chạy, vị trí, lệnh, outbox | Cung cấp lịch sử đã chốt qua giao diện đọc |
| Requests | Sự kiện đã áp dụng và trạng thái yêu cầu | Trả hồ sơ, lịch sử đã phát, số tồn |
| Policy | P8, P4 bất biến, phép so sánh và chi tiết | Tính tỷ lệ và thời hạn cho cả hai luồng |
| Intelligence | Điểm dự báo IT và phiên bản mô hình | Tổng hợp dashboard từ Requests và Policy |
| Copilot | Dấu vết công cụ, nguồn, thời gian, token | Chỉ đọc qua Policy và Intelligence |

Mỗi mô-đun tự ghi dữ liệu của mình trong giao dịch do ca sử dụng điều phối. Khi đọc dashboard, dùng một ảnh nhất quán của PostgreSQL cho số liệu và revision. Mọi truy vấn có điều kiện theo phiên hiện hành. Xem [hợp đồng REST](api/openapi.yaml).

<!-- page -->
## Dữ liệu và nguồn gốc

UCI công bố 141.712 sự kiện thuộc 24.918 sự cố, 36 thuộc tính gồm mã, trạng thái, 32 trường mô tả và hai biến phụ thuộc. Nhật ký ServiceNow đã ẩn danh, bỏ trường văn bản và có thể có dòng giống nhau. Khi dùng lại cần ghi công, dẫn giấy phép và mô tả cách biến đổi. [Amaral, Fantinato và Peres, Incident management process enriched event log, UCI, truy cập 22/12/2026](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### Khảo sát tệp công khai ngày 22/12/2026

Đọc `incident_event_log.csv` trong ZIP bằng Python 3.13 trên Windows. Bỏ tiêu đề, đếm dòng, cột và mã `number` phân biệt cho kết quả khớp cả ba tổng trên. Đếm dấu hỏi trong `resolved_at` thấy 3.141 dòng thuộc 1.556 mã. Lấy dòng đầu theo thứ tự tệp của mỗi mã, có 16.384 mã ở trạng thái New đã có giá trị khác dấu hỏi trong trường này. Có 5 dòng mang trạng thái `-100`. Đây là quan sát trên tệp, chưa phải thống kê số hồ sơ đủ điều kiện.

### Quy tắc chuẩn hóa đề xuất

1. Simulation kiểm tra cột, ghi dấu kiểm tệp, phiên bản biến đổi, nguồn `UCI` hoặc `SYNTHETIC` và số dòng gốc. Ánh xạ mã sang định danh cục bộ, bỏ thông tin người gọi và người xử lý. Dùng nguồn giả lập cho HR, ADMIN và bộ chuẩn demo-v1. Không suy ra lịch làm việc hay phụ thuộc liên phòng.
2. Đọc ngày theo ngày/tháng/năm và phút. Giả định UTC cho đồng hồ thử vì chưa xác minh múi giờ gốc. Sắp theo `sys_updated_at`, `sys_mod_count` và số dòng. Thiếu giờ cập nhật thì cách ly dòng và đánh dấu hồ sơ không hợp lệ cho so sánh. Không gộp các dòng khác vị trí chỉ vì giá trị giống nhau.
3. Tạo OPEN tại `opened_at`. New giữ OPEN, Active và các trạng thái Awaiting chuyển IN_PROGRESS. Chỉ tạo RESOLVED tại `resolved_at` hợp lệ khi có bằng chứng Resolved hoặc Closed trong kỳ. Đóng theo `closed_at` nếu hợp lệ. Chỉ công bố sự kiện khi đồng hồ đến mốc đó, không chuyển nguyên dòng CSV. Các cập nhật cùng trạng thái chỉ bổ sung lịch sử.
4. Một mốc giải quyết phải duy nhất và không trước mốc mở. Nếu hồ sơ mở lại, đảo mốc, sai trạng thái, mâu thuẫn thời gian hoặc không dựng được chuỗi hợp lệ, giữ lý do trong manifest và loại một lần ở nhóm invalidTime. Với hồ sơ đã giải quyết sau mốc chốt, chỉ giữ các sự kiện đến hết kỳ và xếp vào nhóm chưa hoàn tất nếu còn mở tại mốc chốt. Tách riêng hồ sơ thiếu mã để đối soát số dòng trước khi chốt. Hồ sơ bị cách ly không đi vào luồng phát. Hồ sơ hợp lệ chưa xong thuộc unfinished.
5. Giữ riêng tập dùng để đánh giá ML, tuyệt đối không đọc bản tổng kết làm đặc trưng. Ghi bảng Iceberg gồm sự kiện chuẩn hóa cùng bản ghi tổng kết theo mã, phân biệt bằng loại dòng. Gắn mã lô và kiểm tra số dòng, số mã, lý do loại trước khi đánh dấu READY trong danh mục dữ liệu ứng dụng. Đọc theo cặp bảng và snapshot, lọc đúng mã lô. Giữ snapshot khi còn lần chạy hoặc báo cáo tham chiếu.

<!-- page -->
## Mô hình lưu trữ

```mermaid
erDiagram
  DATASET ||--o{ RUN : supplies
  RUN ||--o{ TICKET : contains
  TICKET ||--|{ APPLIED_EVENT : records
  TICKET ||--o| RISK : receives
  RUN ||--o{ COMPARISON : scopes
  COMPARISON ||--o{ RESULT : includes
  DATASET {
    string datasetVersion PK
    string snapshotId
    string batchId
  }
  RUN {
    string runId PK
    string datasetVersion FK
    int revision
    string status
  }
  TICKET {
    string runId PK
    string ticketId PK
    string state
  }
  APPLIED_EVENT {
    string runId PK
    string eventId PK
    string ticketId FK
    int seq
  }
  RISK {
    string runId PK
    string ticketId PK
    string modelVersion
  }
  COMPARISON {
    string comparisonId PK
    string runId FK
    string basePolicy
    string proposedPolicy
  }
  RESULT {
    string comparisonId PK
    string ticketId PK
    string outcome
  }
```

Khóa hồ sơ gồm runId và ticketId. APPLIED_EVENT và RISK tham chiếu cả cặp, mỗi số thứ tự seq chỉ xuất hiện một lần trên mỗi hồ sơ. RESULT tham chiếu mã ở kỳ lịch sử, kể cả hồ sơ chưa xuất hiện trên dashboard. Dùng chuỗi cho snapshotId để tránh mất độ chính xác khi truyền số nguyên lớn qua trình duyệt.

### Trạng thái yêu cầu

```mermaid
stateDiagram-v2
  direction LR
  [*] --> OPEN
  OPEN --> IN_PROGRESS
  OPEN --> RESOLVED
  IN_PROGRESS --> RESOLVED
  RESOLVED --> CLOSED
  CLOSED --> [*]
```

Một yêu cầu có thể dừng ở bất kỳ trạng thái nào vào cuối kỳ. Mốc RESOLVED xác định thời lượng. Việc Pause điều khiển đồng hồ phát lại, còn quy tắc tính thời lượng vẫn là 24/7.

<!-- page -->
## Phát lại và phục hồi

```mermaid
sequenceDiagram
  participant M as Manager
  participant A as API
  participant D as PostgreSQL
  participant W as Worker
  participant K as Kafka
  M->>A: Start
  A->>D: Ghi RUNNING
  W->>D: Ghi outbox
  W->>K: Phát sự kiện
  K-->>W: Nhận sự kiện
  W->>D: Ghi trạng thái
  D-->>W: Commit
  W->>K: Xác nhận
  A-->>M: Báo revision
  M->>A: GET dashboard
  A->>D: Đọc trạng thái
  A-->>M: Số liệu và giờ
```

Outbox là bảng chờ gửi bền vững. Đề xuất chỉ có một sự kiện chờ áp dụng tại một thời điểm để dễ chốt Pause. Khóa Kafka là cặp runId và ticketId. Chọn một phân vùng và một bộ nhận, vẫn kiểm tra seq trong ứng dụng. [Apache Kafka, Introduction, truy cập 22/12/2026](https://kafka.apache.org/0100/getting-started/introduction/).

### Đồng hồ và lệnh

Sắp các sự kiện chuẩn theo giờ, ticketId rồi seq, cố định thứ tự khi nhập. Đề xuất mỗi giây thực tương ứng năm phút mô phỏng ở hệ số 1. Đồng hồ đích bằng mốc tiếp tục cộng thời gian đơn điệu đã trôi nhân 300 và hệ số. Nếu chưa đến sự kiện kế tiếp, hiển thị giờ đích. Nếu còn sự kiện đến hạn chưa áp dụng, giữ giờ ở mốc an toàn và ghi nhận độ trễ. Mọi thay đổi hiển thị, kể cả thay đổi giờ và trạng thái, tăng revision trong giao dịch. Khi có nhiều sự kiện cùng giờ, dùng thêm revision để phân biệt. Tạo cả mốc chấm rủi ro trong lịch phát cho IT công khai nếu mốc này nằm trong kỳ. Hết luồng mới đặt FINISHED.

Start, Pause, Reset và worker cùng khóa bản ghi chỉ đến lần chạy hiện hành. Pause đóng băng tại mốc đã áp dụng. Nếu bản tin đến sau khi đã Pause, giữ trong outbox, xác nhận bản tin và phát lại đúng ID khi đến hạn sau Start. Khi worker khởi động lại, lấy vị trí bền vững và đặt lại mốc thực để không cộng thời gian ngừng máy.

Reset đổi con trỏ sang runId mới trong một giao dịch, cấp revision 0 và giữ lịch sử cũ tách biệt. Bỏ qua bản tin và phản hồi REST có runId cũ, hủy đăng ký cũ và đọc lại danh tính. Khóa lặp theo phiên đăng nhập, đường dẫn và Idempotency-Key. Kiểm tra kết quả cũ sau xác thực và trước kiểm tra trạng thái. Khác nội dung hoặc lệnh đang xử lý trả 409. Chỉ Reset được trả lại kết quả cũ sau khi đổi phiên chạy. Lệnh khác cho runId đã cũ trả 409 kể cả khi trùng khóa.

<!-- page -->
## Hợp đồng sự kiện và lỗi

Ví dụ từ [bộ chuẩn](02-prd.md#bộ-chuẩn-demo-v1) giả định IT-003 chuyển sang IN_PROGRESS lúc 01:00 và giải quyết lúc 06:00. Mã snapshot bên dưới chỉ dùng minh họa.

```json
{
  "schemaVersion": 1,
  "eventId": "evt-003-3",
  "runId": "run-01",
  "datasetVersion": "demo-v1",
  "snapshotId": "101",
  "policyId": "P8",
  "source": "SYNTHETIC",
  "sourceRef": "demo-v1/IT-003/3",
  "ticketId": "IT-003",
  "department": "IT",
  "seq": 3,
  "occurredAt": "2026-01-01T06:00:00Z",
  "state": "RESOLVED"
}
```

eventId ổn định qua các lần gửi lại cùng sự kiện. seq bắt đầu từ 1. Giờ phát thực nằm trong log vận hành. P4 chỉ xuất hiện trong phép so sánh. Từ chối phiên bản schema lạ, trường ngoài hợp đồng hoặc sai liên kết với manifest.

| Sự cố | Xử lý và nguồn khôi phục |
| --- | --- |
| Ghi Iceberg xong, PostgreSQL lỗi | Chưa công bố lô. Đối chiếu mã lô và dấu kiểm với snapshot đã ghi trước khi thử lại. Nếu trạng thái commit chưa rõ, tra catalog trước khi ghi thêm. |
| Kho đối tượng hoặc catalog lỗi | Dừng công bố và phép đọc mới phụ thuộc kho, trả 503. Dashboard và phép so sánh đã lưu đọc PostgreSQL. Không tự chọn snapshot mới nhất. |
| Kafka lỗi hoặc mất xác nhận | Giữ outbox tới khi áp dụng. Gửi lại cùng ID sau 1, 2, 4 giây. Hết lượt chuyển ERROR, báo vị trí và khôi phục nguồn trước Reset. |
| PostgreSQL lỗi khi nhận | Rollback, chưa xác nhận offset. Thử lại cùng bản tin sau khi kết nối phục hồi. Nếu đã commit nhưng mất xác nhận, khóa duy nhất ngăn đếm lại. |
| Nhảy seq hoặc trùng khác nội dung | Ghi lỗi và dừng phiên. Đối chiếu chuỗi với snapshot, sửa nguồn bằng phiên bản mới nếu cần. Không áp dụng vượt khoảng trống. |

Trong một giao dịch nhận, kiểm tra lại lần chạy và thời điểm, ghi sự kiện, hồ sơ, điểm nếu có, vị trí, revision và hoàn tất outbox. Chỉ xác nhận sau commit. Lỗi PostgreSQL kéo dài thì worker dừng nhận, báo không sẵn sàng và ghi ERROR khi kho phục hồi. [PostgreSQL, Transactions, truy cập 22/12/2026](https://www.postgresql.org/docs/current/tutorial-transactions.html).

<!-- page -->
## So sánh và giải thích

```mermaid
sequenceDiagram
  participant M as Manager
  participant P as Policy
  participant H as Iceberg
  participant D as PostgreSQL
  participant C as Copilot
  participant L as LLM
  M->>P: Thử P8 và P4
  P->>H: Đọc snapshot
  H-->>P: Hồ sơ cuối kỳ
  P->>D: Kiểm tra runId và lưu kết quả
  P-->>M: Mã so sánh
  M->>C: Hỏi theo comparisonId
  C->>L: Câu hỏi đã lọc
  L-->>C: Chọn công cụ
  C->>P: Kiểm tra quyền và đọc so sánh
  P->>D: Tra kết quả
  D-->>P: Bản đã lưu
  P-->>C: Dữ kiện và tham chiếu
  C->>L: Dữ kiện cần thiết
  L-->>C: Bản giải thích
  C-->>M: Trả sau khi kiểm chứng
```

Snapshot là phiên bản bảng tại lần ghi. Phát lại là cách ứng dụng đưa từng sự kiện của phiên bản đó vào đồng hồ mô phỏng. Khi so sánh, đọc trực tiếp dòng tổng kết theo snapshot và lô, tính cả hai ngưỡng trong cùng lượt. Ghi đầu mục, chi tiết, phiên bản quy tắc và kết quả lặp trong một giao dịch ngắn. Nếu Reset xảy ra trong lúc đọc, bỏ kết quả và trả 409. [PyIceberg, Table, truy cập 22/12/2026](https://py.iceberg.apache.org/reference/pyiceberg/table/).

Với demo-v1, IT-001 mất 2 giờ, IT-002 mất 4 giờ, IT-003 mất 6 giờ, IT-004 mất 8 giờ, IT-005 mất 9 giờ và IT-006 đang xử lý. Có 5 hồ sơ hợp lệ, 1 unfinished và 0 invalidTime. P8 đạt 4/5 (80%), P4 đạt 2/5 (40%), chênh lệch âm 40 điểm phần trăm. IT-003 và IT-004 đổi từ đạt sang trễ. IT-005 trễ cả hai. Mẫu rỗng trả NO_DATA và tỷ lệ null.

### Kênh WebSocket

Trình duyệt mở `/ws/runs/{runId}` cùng nguồn qua WSS. Kiểm tra Origin, cookie phiên, vai trò và runId lúc bắt tay và trước khi phát. API đọc revision PostgreSQL theo chu kỳ đề xuất 250 ms. Gửi thông báo gộp sau commit, ví dụ dưới đây.

```json
{"type":"changed","runId":"run-01","revision":17}
```

Trình duyệt đăng ký trước, tải REST sau và bỏ thông báo cũ. Khi nhảy revision hoặc mất mạng, đánh dấu cũ và đọc lại. Thử kết nối lại sau 1, 2, 4 rồi tối đa 8 giây. Mã đóng 4001 yêu cầu đăng nhập, 4003 dừng truy cập, 4009 yêu cầu đọc getMe để đổi phiên. Không nhận lệnh điều khiển qua kênh này.

<!-- page -->
## Dự báo IT

Đề xuất một mô hình hồi quy logistic vì có thể huấn luyện trên bảng nhỏ và kiểm tra hệ số. Chỉ chấm sự cố UCI còn mở đúng một giờ sau khi tiếp nhận, sau mọi cập nhật cùng mốc. Worker lập mốc chấm trong lịch phát, lưu tối đa một điểm mỗi hồ sơ. Nhãn dương khi thời lượng giải quyết hợp lệ vượt 8 giờ. Hồ sơ chưa có kết quả cuối hoặc không hợp lệ không có nhãn. Ghi số bị loại để đánh giá sai lệch chọn mẫu. [scikit-learn, LogisticRegression, truy cập 22/12/2026](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html).

Để tránh chọn mẫu theo tương lai, dựng tập ứng viên tại mốc một giờ từ các sự kiện quan sát được trước khi lọc theo nhãn cuối. Báo riêng số ứng viên bị loại do chất lượng dữ liệu. Đặc trưng cho phép gồm giờ mở, thứ trong tuần, số lần cập nhật đến mốc chấm, trạng thái chuẩn gần nhất và mức ưu tiên tại lần cập nhật đã quan sát. Dùng nhóm chưa biết nếu thiếu ưu tiên. Không lấy giá trị cuối điền ngược. Cấm dùng `made_sla`, thời gian giải quyết hoặc đóng, người giải quyết, mã đóng và tổng cập nhật cuối kỳ. Tạo đặc trưng từ phần lịch sử đã cắt trước khi nối nhãn.

Sắp theo giờ mở, chia theo hai mốc thời gian gần phân vị 60% và 80%, giữ các trường hợp trùng giờ cùng phía. Mỗi mã thuộc đúng một tập. Loại khỏi tập trước những hồ sơ chưa biết nhãn tại biên tiếp theo. Chỉ khớp bộ mã hóa và mô hình trên tập huấn luyện. Đường cơ sở dự báo dương cho mọi hồ sơ, dùng tỷ lệ dương huấn luyện làm điểm hằng để so đường cong. Chọn ngưỡng trên validation và khóa trước test. Xem [đánh giá](05-test-and-ai-evaluation.md#đánh-giá-dự-báo).

Điểm chỉ có nghĩa cho P8 và nhóm còn mở sau một giờ. Khi mô hình lỗi, trả trạng thái thiếu dự báo, ghi lý do và tiếp tục tính SLA. Không suy ra xác suất P4 hoặc nguyên nhân chậm từ hệ số.

## Quyền và bằng chứng

Đề xuất cookie HttpOnly, Secure, SameSite=Strict, thời hạn 30 phút, kiểm tra nguồn cho lệnh ghi và giới hạn 10 câu hỏi mỗi phút mỗi phiên. Máy chủ xác thực lại từng lần gọi, thu hồi phiên khi đăng xuất và đóng socket. Kiểm tra phụ thuộc trước bản demo. [OWASP, WebSocket Security, truy cập 22/12/2026](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html).

Copilot chỉ có `readComparison(runId, comparisonId)` và `readRisk(runId, ticketId)`. Máy chủ ràng buộc tham số với ngữ cảnh đã chọn, kiểm tra quyền trước và sau lời gọi, giới hạn một công cụ mỗi câu. Kiểm tra runId từ URL trước khi truy vấn. Nếu tài nguyên không tồn tại trong phiên được phép đọc, trả 404. Xem câu hỏi và nội dung nguồn là dữ liệu không đáng tin. Chặn chỉ thị đổi quyền và lệnh ghi. Đối chiếu số và mã với trường nguồn, nếu lệch thì loại câu trả lời. Hết thời gian hoặc lỗi LLM trả 503 kèm mã truy vết. Không tự gọi lại có tính phí.

Ghi audit gồm mã phiên đã thay thế, thao tác, thời gian, kết quả, runId, revision, snapshot, phiên bản chính sách, mô hình, prompt, công cụ và tham chiếu khi có. Không ghi mật khẩu, cookie, nội dung hỏi thô hoặc dữ liệu cá nhân. Đo tuổi outbox, lượt gửi lại, lỗi, số trùng, độ trễ từng chặng, token và chi phí theo [kế hoạch đo](05-test-and-ai-evaluation.md).

<!-- page -->
## Nguyên tắc và mẫu thiết kế

Các đề xuất này định hướng review mã sau khi duyệt kiến trúc. Mỗi quyết định chỉ áp dụng ở nơi có vấn đề tương ứng.

| SOLID | Áp dụng và cách kiểm tra |
| --- | --- |
| Single Responsibility | Policy chỉ chấm thời hạn. Thử hàm với dữ liệu trong bộ nhớ, không cần Kafka. |
| Open/Closed | Truyền ngưỡng dưới dạng dữ liệu. Chạy cùng hàm ở hai mốc mà không thêm nhánh theo mã. |
| Liskov Substitution | Bộ đọc giả và bộ đọc Iceberg cùng báo thiếu snapshot. Chạy chung bộ thử hợp đồng. |
| Interface Segregation | Copilot chỉ thấy hai giao diện đọc. Kiểm tra công cụ công bố không có Reset. |
| Dependency Inversion | Simulation nhận đồng hồ qua giao diện. Dùng đồng hồ giả để thử Pause đúng ranh giới. |

| Mẫu | Vấn đề và cách đơn giản hơn | Quyết định và phép thử |
| --- | --- | --- |
| Strategy | Policy chỉ đổi ngưỡng. Hàm nhận số giây là đủ. | Hoãn lớp chiến lược. Thử đúng mốc và quá một giây. |
| Factory Method | Intelligence mới có một mô hình. Có thể khởi tạo trực tiếp. | Hoãn. Thử thiếu tệp mô hình. |
| Adapter | Simulation phải đọc snapshot. Có thể gọi thư viện trực tiếp. | Dùng để tách PyIceberg. Thử sai mã lô và thiếu kho. |
| Repository | Requests cần truy vấn theo phiên ở nhiều nơi. Có thể viết SQL tại từng ca. | Dùng bộ truy vấn hẹp. Thử hai phiên trùng mã hồ sơ. |
| Observer | Dashboard cần biết khi trạng thái đổi. Có thể tải định kỳ cả bảng. | Dùng thông báo revision qua WebSocket. Thử mất thông báo. |
| State | Simulation có ít chuyển tiếp. Bảng trạng thái đủ rõ. | Hoãn lớp theo trạng thái. Thử Pause từ READY. |
| Command | Start và Reset cần xử lý lặp. Có thể dùng hàm nhận mã lệnh. | Hoãn lớp lệnh. Thử hai Reset đồng thời cùng khóa. |
| Facade | Copilot cần ghép quyền với dữ liệu. Gọi trực tiếp từng kho dễ bỏ lọt quyền. | Dùng cổng đọc chung. Thử truy vấn khác phiên. |
| Chain of Responsibility | Identity có bước kiểm tra cố định. Hàm kiểm tra tuần tự là đủ. | Hoãn chuỗi động. Thử phiên hết hạn trước khi gọi công cụ. |
| Unit of Work | Requests và Simulation cùng ghi. Có thể commit từng bảng riêng. | Dùng giao dịch chung của trình điều khiển. Gây lỗi giữa hai ghi và kiểm tra rollback. |
