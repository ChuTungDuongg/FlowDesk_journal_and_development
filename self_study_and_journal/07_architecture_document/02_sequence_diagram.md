# Sequence diagram

Sequence diagram mô tả thứ tự trao đổi giữa các thành phần trong một kịch bản. Thời gian đi từ trên xuống; mỗi đường sống là một người hoặc thành phần, và mũi tên mang tên thông điệp. Nêu cả nhánh lỗi quan trọng thay vì chỉ vẽ đường thành công.

```mermaid
sequenceDiagram
    participant M as Manager
    participant A as API
    participant P as Policy
    participant R as Repository
    M->>A: So sánh
    A->>P: Tính
    P->>R: Đọc
    R-->>P: Hồ sơ
    P-->>A: Kết quả
    A-->>M: Phản hồi
```

Đây là sơ đồ khái niệm, không khẳng định hợp đồng triển khai thực tế. Với FlowDesk, ghi rõ nguồn là lịch sử đã chốt, P8 và P4 dùng cùng tập hồ sơ; nếu không có hồ sơ đủ điều kiện thì trả `NO_DATA`. Mở rộng sơ đồ với lỗi quyền hoặc lưu thất bại khi đang thiết kế ca sử dụng tương ứng.

Khi review, hỏi: thành phần nào chịu trách nhiệm quyết định, đâu là ranh giới giao dịch và điều gì xảy ra nếu lời gọi thất bại hoặc lặp lại? Sequence diagram thể hiện tương tác, không thay thế đặc tả trạng thái và dữ liệu.
