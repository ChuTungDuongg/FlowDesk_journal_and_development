# Clean Architecture — kiến thức bổ sung

Clean Architecture đặt quy tắc nghiệp vụ ở phía trong và các chi tiết như HTTP, database ở phía ngoài. Quy tắc phụ thuộc hướng vào trong: mã miền không cần biết framework đang dùng. Đây là mô hình kiến trúc, còn clean code là chất lượng đọc hiểu trong từng đoạn mã.

```mermaid
flowchart LR
    HTTP --> UC[Use case]
    UC --> Domain[Quy tắc miền]
    UC --> Port[Repository port]
    Adapter[PostgreSQL adapter] --> Port
```

Use case phụ thuộc vào một hợp đồng nhỏ để lấy lịch sử; adapter cụ thể thực hiện hợp đồng. Dữ liệu qua ranh giới nên có hình dạng rõ ràng và lỗi được chuyển thành phản hồi phù hợp tại lớp HTTP. Thành phần trong không nên trả trực tiếp đối tượng response của framework.

Không có cấu trúc thư mục bắt buộc. Một dự án nhỏ có thể bắt đầu bằng `domain/`, `application/`, `adapters/` và `api/`; sau đó tổ chức theo tính năng nếu điều đó giúp định vị thay đổi tốt hơn. Kiểm tra dependency theo hướng mong muốn và viết test hành vi trước khi thêm trừu tượng.
