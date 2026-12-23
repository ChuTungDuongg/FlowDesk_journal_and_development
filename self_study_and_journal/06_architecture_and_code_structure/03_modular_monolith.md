# Modular monolith

Modular monolith là một ứng dụng triển khai như một đơn vị nhưng chia thành các mô-đun có trách nhiệm và ranh giới rõ. Các mô-đun gọi nhau qua hợp đồng công khai thay vì tự ý sửa dữ liệu nội bộ của nhau. Một monolith đơn giản hơn nhiều dịch vụ về triển khai, nhưng không tự động có ranh giới tốt.

FlowDesk đề xuất các mô-đun Identity, Simulation, Requests, Policy, Intelligence và Copilot. Ví dụ Policy sở hữu phép so sánh SLA, Requests quản lý hồ sơ. Đây là thiết kế dự kiến, chưa phải phần mềm đã triển khai.

## Xây ranh giới

Mỗi mô-đun có API công khai, chủ sở hữu dữ liệu và quy tắc kiểm thử. Ghi rõ ai được ghi dữ liệu, cách xử lý lỗi và giao dịch khi thao tác đi qua nhiều mô-đun. Tránh import sâu vào chi tiết nội bộ. Có thể dùng kiểm tra phụ thuộc để ngăn vòng lặp.

Triển khai chung giúp đổi hợp đồng cùng lúc, nhưng lỗi hoặc tải trong một phần có thể ảnh hưởng phần khác. Chỉ cân nhắc tách dịch vụ khi có nhu cầu vận hành hoặc quy mô được đo; việc tách kéo theo mạng, nhất quán dữ liệu và quan sát hệ thống.
