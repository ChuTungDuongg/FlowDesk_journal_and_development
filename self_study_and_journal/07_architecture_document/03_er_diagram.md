# ER diagram

ER diagram mô tả thực thể, thuộc tính, khóa và quan hệ dữ liệu. Bắt đầu từ câu hỏi nghiệp vụ; chọn rõ quan hệ một-nhiều, nhiều-nhiều và tính bắt buộc trước khi quyết định bảng vật lý.

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : owns
    CUSTOMER {
        int id PK
        string name
    }
    ORDER {
        int id PK
        int customer_id FK
        string status
    }
```

Hình nói rằng một khách hàng có thể có nhiều đơn hàng; mỗi đơn hàng tham chiếu một khách hàng trong mô hình đơn giản này. Nếu cần giữ tên khách tại lúc đặt hàng, cần phân biệt bản chụp lịch sử với tên hiện tại. Ký hiệu trong hình là quy ước minh họa; khi dùng crow's foot, thêm chú giải.

Kiểm tra khóa chính, khóa ngoại, tính duy nhất, trường bắt buộc và quy tắc xóa. ERD không tự thể hiện mọi quy tắc, chẳng hạn ngày giao không được trước ngày đặt; ghi constraint hoặc quy tắc đó bên cạnh. Đối chiếu mô hình với dữ liệu ví dụ và ca lỗi trước khi tạo migration.

## Ôn vấn đáp

Hãy vẽ lại ví dụ trên giấy, giải thích từng quan hệ và nêu một trường hợp lỗi. Khi thêm một yêu cầu mới, phần nào của tài liệu cần đổi?
