# SOLID: năm cách nhìn về thiết kế

SOLID là các nguyên tắc hỗ trợ thay đổi an toàn, không phải yêu cầu tạo thêm interface cho mọi lớp. Hãy bắt đầu từ chỗ đang thay đổi hoặc khó kiểm thử.

## S — Single Responsibility

Một mô-đun nên có một lý do thay đổi chính. Quy tắc tính SLA và cách xuất báo cáo thay đổi vì những lý do khác nhau; tách chúng giúp sửa định dạng mà không đụng phép tính.

## O — Open/Closed

Cho phép bổ sung cách tính bằng một hợp đồng ổn định, thay vì liên tục sửa một chuỗi `if` ở khắp nơi. Chỉ tạo điểm mở rộng khi thực sự có các biến thể; nếu chỉ có một quy tắc đơn giản, hàm thuần có thể đủ.

## L — Liskov Substitution

Một đối tượng thay thế phải giữ các cam kết của kiểu được dùng: đầu vào hợp lệ, kết quả và lỗi có thể dự đoán. Một repository giả luôn trả thành công, trong khi repository thật có thể báo không tìm thấy, sẽ che mất một hành vi quan trọng trong test.

## I — Interface Segregation

Tách hợp đồng theo nhu cầu của bên dùng. Màn hình chỉ đọc không nên phụ thuộc vào giao diện bắt buộc có cả `delete` và `update`. Giao diện nhỏ giúp fake dễ xây dựng và giảm quyền ngoài ý muốn.

## D — Dependency Inversion

Quy tắc nghiệp vụ nên phụ thuộc vào hợp đồng do nghiệp vụ cần, còn chi tiết như PostgreSQL triển khai hợp đồng đó. Truyền repository vào hàm hoặc lớp giúp thay bằng bộ nhớ khi kiểm thử. Đảo chiều phụ thuộc là hướng phụ thuộc của mã; dependency injection là một cách cung cấp đối tượng, không phải từ đồng nghĩa.

## Thử áp dụng

Với chức năng so sánh P8/P4, viết hàm thuần nhận danh sách hồ sơ đủ điều kiện và trả kết quả. Phần đọc dữ liệu, xác thực và lưu báo cáo ở rìa. Kiểm thử ranh giới, mẫu số bằng 0 và dữ liệu không hợp lệ theo đặc tả trước khi cân nhắc thêm lớp trừu tượng.
