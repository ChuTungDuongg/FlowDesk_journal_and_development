# Triển khai thử trên một máy

Bản nháp v0.1 · Chờ review · Dự kiến, chưa chạy được ở phiên bản tài liệu

## Môi trường đề xuất

Dành một máy 4 lõi CPU, RAM 16 GB, còn trống 20 GB, Docker Engine với Compose v2 và một trình duyệt Chromium. Đây là giả định lập kế hoạch. Đo lại trên máy dùng để trình diễn. Dịch vụ LLM dự kiến gọi qua mạng, chưa chốt nhà cung cấp, giá hay phiên bản. Mô hình dự báo chạy bằng CPU trong worker.

| Dịch vụ dự kiến | Dữ liệu và cấu hình | Dấu hiệu sẵn sàng cần kiểm tra |
| --- | --- | --- |
| postgres | Dữ liệu ứng dụng và schema catalog tách quyền, volume riêng | Kết nối được, đọc schema đúng phiên bản và thử rollback |
| objectstore | Kho tương thích S3, volume riêng cho tệp Iceberg | Ghi, đọc và dọn một đối tượng thử trong vùng dành cho kiểm tra |
| kafka | Một broker, một phân vùng, đĩa lưu riêng | Đọc metadata và kiểm tra gửi nhận trên kênh thử |
| worker | Cùng bản mã với API, có tác vụ nhập lô và đọc tệp mô hình | Đọc đúng snapshot, kết nối broker và ghi nhận nhịp hoạt động |
| api | Phục vụ web, REST và WebSocket cùng nguồn | Đọc phiên hiện hành, thử xác thực và bắt tay socket |

SQL Catalog dùng PostgreSQL, không cần thêm tiến trình catalog. Cô lập kho và broker trong mạng Compose. Chỉ công bố giao diện trên máy trình diễn với HTTPS cục bộ và chứng chỉ được trình duyệt tin cậy. Trạng thái container đang chạy chưa đủ xác nhận phụ thuộc đã sẵn sàng. [Docker, Control startup and shutdown order, truy cập 22/12/2026](https://docs.docker.com/compose/how-tos/startup-order/).

### Cấu hình minh họa

Dự kiến, chưa chạy được ở phiên bản tài liệu. Các tên biến dưới đây dùng để thống nhất thiết kế. Cấp riêng thông tin đăng nhập kho, cơ sở dữ liệu, tài khoản Manager và khóa LLM qua cơ chế secret cục bộ. Chỉ giao secret cho tiến trình cần dùng.

```dotenv
APP_ORIGIN=https://localhost:8443
DB_HOST=postgres
DB_SCHEMA=flowdesk
ICEBERG_CATALOG_TYPE=sql
ICEBERG_CATALOG_SCHEMA=iceberg
ICEBERG_WAREHOUSE=s3://flowdesk/warehouse
S3_ENDPOINT=http://objectstore:9000
KAFKA_BOOTSTRAP_SERVERS=kafka:9092
DATASET_VERSION=demo-v1
TZ=UTC
```

<!-- page -->
## Khởi động và nạp dữ liệu

Dự kiến, chưa chạy được ở phiên bản tài liệu. Repo hiện có đặc tả. Các lệnh sau phụ thuộc tệp Compose, ảnh dịch vụ và các tác vụ sẽ được viết sau khi duyệt thiết kế.

1. Xác nhận đúng thư mục, tên dự án Compose và volume riêng. Kiểm tra cấu hình bằng chế độ im lặng để tránh in secret. Khởi động PostgreSQL, kho đối tượng và Kafka, chờ các phép kiểm tra ở bảng trên.
2. Tạo schema, catalog, vùng chứa và kênh sự kiện theo phiên bản đã chốt. Chuẩn bị tệp ngoài Git ở chế độ chỉ đọc. Chọn bộ sáu hồ sơ để kiểm tra phép tính hoặc lô UCI đã chuẩn hóa kèm hai phòng giả lập để diễn tập. Ghi công nguồn và nhãn theo [quy tắc nhập](03-architecture.md#dữ-liệu-và-nguồn-gốc).
3. Chạy nhập một lần theo mã lô. Kiểm số dòng, số hồ sơ, lý do loại và dấu kiểm. Đọc lại snapshot bằng quyền của API. Chỉ công bố khi số tổng khớp. Nếu lặp tác vụ, dùng lại lô đã xác nhận.
4. Chuẩn bị tài khoản Manager, mô hình P8 đã khóa cho lô công khai và cấu hình LLM cho ca đầy đủ. Khởi động worker rồi API. Kiểm tra READY, runId, datasetVersion và snapshotId trước Start.

```text
docker compose -p flowdesk config --quiet
docker compose -p flowdesk up -d postgres objectstore kafka
docker compose -p flowdesk run --rm worker init
docker compose -p flowdesk run --rm worker import
docker compose -p flowdesk up -d worker api
docker compose -p flowdesk ps
```

### Kiểm tra nhanh và đặt lại

Với demo-v1, đăng nhập rồi chạy Start, Pause và tiếp tục. Cuối kỳ dashboard IT còn một việc. Thử P4 thấy hai mã thay đổi và chênh lệch âm 40 điểm phần trăm. Dữ liệu này không có điểm dự báo. Kiểm tra cảnh báo bằng lô UCI trong một lần diễn tập riêng theo [TC-13](05-test-and-ai-evaluation.md#tính-đúng-và-khả-năng-phục-hồi).

Trước Reset, lưu mã lần chạy và bằng chứng còn cần. Xác nhận trên giao diện, gửi một khóa lặp, đọc lại getMe và kiểm tra runId mới ở READY, revision 0. Kiểm tra phiên bản dữ liệu vẫn khớp và màn hình cũ không nhận sự kiện mới. Reset chỉ tạo lần phát lại khác trên cùng lô. Muốn đổi bộ dữ liệu, dừng phiên thử, cấu hình lô trong môi trường thử riêng rồi thực hiện lại quy trình nhập.

### Dừng dịch vụ

Dự kiến, chưa chạy được ở phiên bản tài liệu. Pause nếu đang chạy, chờ giao dịch đang xử lý hoàn tất, dừng API và worker bằng `docker compose -p flowdesk stop api worker`, sau đó chạy `docker compose -p flowdesk stop`. Giữ volume để đối soát và khởi động lại.

<!-- page -->
## Xử lý sự cố trong buổi diễn tập

| Hiện tượng | Kiểm tra và phục hồi | Xác nhận sau xử lý |
| --- | --- | --- |
| UI báo 401 hoặc socket không mở | Kiểm tra HTTPS, chứng chỉ, Origin và hạn cookie. Đăng nhập lại đúng nguồn. | getMe và socket cùng runId. |
| Đồng hồ chạy nhưng số liệu đứng yên | So thời điểm sự kiện kế tiếp, nhịp worker, tuổi outbox và kết nối Kafka. Khôi phục broker và để worker gửi lại cùng ID. | Số đã áp dụng tăng một lần mỗi ID. |
| Số liệu lệch sau Reset | So runId, revision, khóa lặp và bản tin muộn. Bỏ phản hồi cũ, kết nối lại và tải REST. | Phiên mới không chứa hồ sơ phiên cũ. |
| Thiếu snapshot | Kiểm tra endpoint, quyền, metadata catalog, mã lô và tệp dữ liệu. Khôi phục đúng phiên bản đã chốt. | Đọc lại đúng số hồ sơ và dấu kiểm. |
| API báo 503 khi so sánh | Kiểm tra kho và giao dịch. Nếu đã có comparisonId, đọc kết quả đã lưu trước khi gửi lại. | Chỉ một bản ghi cho cùng khóa hợp lệ. |
| Không thấy cảnh báo | Kiểm tra nhãn nguồn, mốc một giờ, tệp mô hình, điểm và ngưỡng P8. | Đúng lý do thiếu điểm hoặc thấy cảnh báo hợp lệ. |
| Copilot ngừng phản hồi | Kiểm tra giới hạn gọi, mạng, mã truy vết và trạng thái nhà cung cấp. Giữ bảng số liệu cho người quản lý. | Thử lại có chủ đích và kiểm tra chứng cứ. Nếu còn lỗi, đánh dấu phần AI chưa đạt. |

Khi gặp ERROR, lưu mã lô, lần chạy, revision cuối và lỗi đã lọc. Đối chiếu [ranh giới giao dịch](03-architecture.md#hợp-đồng-sự-kiện-và-lỗi) trước khi khôi phục. Nếu dữ liệu sai, tạo phiên bản đã sửa và giữ phiên bản cũ để tái lập. Nếu chỉ lỗi hạ tầng, khôi phục phụ thuộc rồi Reset và đối chiếu [TC-09, TC-10](05-test-and-ai-evaluation.md#tính-đúng-và-khả-năng-phục-hồi).
