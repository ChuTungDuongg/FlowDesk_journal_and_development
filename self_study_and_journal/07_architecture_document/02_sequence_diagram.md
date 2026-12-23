# Sequence diagram

Sequence diagram mô tả thứ tự trao đổi giữa các thành phần trong một kịch bản. Thời gian đi từ trên xuống; mỗi đường sống là một người hoặc thành phần, và mũi tên mang tên thông điệp. Nêu cả nhánh lỗi quan trọng thay vì chỉ vẽ đường thành công.

```mermaid
sequenceDiagram
    participant M as Khách hàng
    participant A as API
    participant P as OrderService
    participant R as Repository
    M->>A: Xem đơn hàng
    A->>P: Đọc đơn
    P->>R: Đọc
    R-->>P: Đơn hàng
    P-->>A: Kết quả
    A-->>M: Phản hồi
```

Ví dụ khách xem một đơn hàng: API nhận mã, OrderService điều phối, Repository đọc dữ liệu và trả ngược. Thêm nhánh đơn không tồn tại và kiểm tra quyền trước khi trả kết quả.

Khi review, hỏi: thành phần nào chịu trách nhiệm quyết định, đâu là ranh giới giao dịch và điều gì xảy ra nếu lời gọi thất bại hoặc lặp lại? Sequence diagram thể hiện tương tác, không thay thế đặc tả trạng thái và dữ liệu.

## Ôn vấn đáp

Hãy vẽ lại ví dụ trên giấy, giải thích từng quan hệ và nêu một trường hợp lỗi. Khi thêm một yêu cầu mới, phần nào của tài liệu cần đổi?
