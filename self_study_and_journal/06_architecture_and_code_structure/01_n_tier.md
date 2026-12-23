# Kiến trúc nhiều tầng

N-tier chia trách nhiệm theo lớp: giao diện nhận thao tác, tầng ứng dụng điều phối ca sử dụng, tầng nghiệp vụ thực thi quy tắc và tầng dữ liệu trao đổi với kho. Đây là cách phân chia logic; số tầng logic không nhất thiết bằng số máy hay số tiến trình triển khai.

```mermaid
flowchart LR
    UI[Giao diện] --> App[Ứng dụng]
    App --> Domain[Nghiệp vụ]
    App --> Adapter[Adapter dữ liệu]
    Adapter --> DB[(Database)]
    Adapter -.-> Domain
```

Ví dụ so sánh SLA: API kiểm tra đầu vào, ca sử dụng yêu cầu dữ liệu lịch sử, hàm nghiệp vụ phân loại và tính kết quả, adapter lưu hoặc đọc dữ liệu. Không đưa phép tính vào route lẫn câu SQL ở nhiều nơi. Tuy vậy không cần tạo lớp trung gian chỉ chuyển nguyên tham số nếu không có trách nhiệm riêng.

Kiểm thử hàm nghiệp vụ với dữ liệu nhỏ, rồi thêm kiểm thử tích hợp giữa adapter và database. Chú ý transaction, lỗi I/O và thời gian UTC ở biên. Mũi tên phụ thuộc mã có thể hướng vào hợp đồng nghiệp vụ, trong khi luồng chạy thực tế gọi adapter thông qua hợp đồng đó.
