# Mô hình C4

C4 là cách kể kiến trúc bằng nhiều mức phóng to. Mỗi hình cần người đọc, mục đích, ranh giới, chú giải và các quan hệ có nhãn. Đừng vẽ cả bốn mức nếu một mức không giúp trả lời câu hỏi nào.

1. **Context:** hệ thống đang xét, người dùng và hệ thống bên ngoài. Ví dụ khách mua hàng tương tác với cửa hàng trực tuyến; cổng thanh toán ở ngoài ranh giới.
2. **Container:** các ứng dụng hoặc kho dữ liệu chạy độc lập, như web/API, worker và database. Container trong C4 không nhất thiết là Docker container.
3. **Component:** các khối trách nhiệm bên trong một container, chẳng hạn bộ điều phối so sánh và adapter đọc dữ liệu.
4. **Code:** lớp, hàm hoặc cấu trúc mã khi cần giải thích chi tiết; UML class diagram là một cách thể hiện, không phải bắt buộc.

```mermaid
flowchart TB
    A[Context: Khách hàng và cửa hàng] --> B[Container: Browser và API]
    B --> C[Component: API và OrderService]
    C --> D[Code: OrderService và Order]
```

Ví dụ chỉ minh họa mức độ; xem `docs/03-architecture.md` để biết quyết định dự kiến của FlowDesk. Đảm bảo quan hệ giữa các mức nhất quán và ghi công nghệ hoặc giao thức khi chúng có ích cho người đọc.

## Ôn vấn đáp

Hãy vẽ lại ví dụ trên giấy, giải thích từng quan hệ và nêu một trường hợp lỗi. Khi thêm một yêu cầu mới, phần nào của tài liệu cần đổi?
