# Phi chuẩn hóa có kiểm soát

Phi chuẩn hóa là cố ý lưu dữ liệu dẫn xuất hoặc lặp lại để phục vụ một nhu cầu đọc. Ví dụ dashboard có thể giữ tổng số đơn hàng theo cửa hàng, thay vì đếm toàn bộ sự kiện cho mỗi lần tải. Đổi lại, tổng này phải được cập nhật và đối soát với nguồn.

## Trước khi thêm bản sao

Xác định truy vấn chậm bằng số đo, dữ liệu nguồn và độ trễ có thể chấp nhận. Có thể bắt đầu bằng index hoặc tối ưu truy vấn. Nếu vẫn cần bản tổng hợp, ghi rõ khóa, cách tính, thời điểm cập nhật và ai sở hữu nó.

```mermaid
flowchart LR
    A[Order và OrderItem] --> B[Phép tổng hợp]
    B --> C[SalesSummary]
```

Cần xử lý cập nhật lặp, lỗi giữa chừng và xây dựng lại từ nguồn. Nếu cập nhật bất đồng bộ, hiển thị thời điểm dữ liệu và chấp nhận khả năng cũ; nếu yêu cầu nhất quán tức thời, cân nhắc giao dịch và chi phí khóa. Test tạo, sửa, phát lại sự kiện trùng và đối chiếu sau khi phục hồi.

Với FlowDesk, phân biệt trạng thái dashboard theo giờ mô phỏng với kết quả đối chiếu lịch sử đã chốt. Chúng trả lời hai câu hỏi khác nhau và không nên dùng chung một tổng chỉ vì cùng mang tên SLA.

## Ôn vấn đáp

Hãy vẽ lại ví dụ trên giấy, giải thích từng quan hệ và nêu một trường hợp lỗi. Khi thêm một yêu cầu mới, phần nào của tài liệu cần đổi?
