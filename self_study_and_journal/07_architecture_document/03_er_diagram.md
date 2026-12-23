# ER diagram

ER diagram mô tả thực thể, thuộc tính, khóa và quan hệ dữ liệu. Bắt đầu từ câu hỏi nghiệp vụ; chọn rõ quan hệ một-nhiều, nhiều-nhiều và tính bắt buộc trước khi quyết định bảng vật lý.

```mermaid
erDiagram
    DEPARTMENT ||--o{ REQUEST : owns
    DEPARTMENT {
        int id PK
        string name
    }
    REQUEST {
        int id PK
        int department_id FK
        string status
    }
```

Hình nói rằng một phòng có thể có nhiều yêu cầu; mỗi yêu cầu tham chiếu một phòng trong mô hình đơn giản này. Nếu phòng của yêu cầu thay đổi và cần xem lịch sử, cần mô hình thời gian riêng. Ký hiệu trong hình là quy ước minh họa; khi dùng crow's foot, thêm chú giải.

Kiểm tra khóa chính, khóa ngoại, tính duy nhất, trường bắt buộc và quy tắc xóa. ERD không tự thể hiện mọi quy tắc, chẳng hạn thời gian giải quyết không được trước thời gian mở; ghi constraint hoặc quy tắc đó bên cạnh. Đối chiếu mô hình với dữ liệu ví dụ và ca lỗi trước khi tạo migration.
