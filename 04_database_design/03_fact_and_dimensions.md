# Fact và Dimension

Fact lưu phép đo ở một grain rõ ràng; dimension mô tả góc nhìn. Ví dụ cửa hàng: một hàng FactSaleItem là một sản phẩm trong một đơn bán. Nó có quantity, unit_price, amount và các khóa tham chiếu ngày, cửa hàng, sản phẩm.

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_SALE_ITEM : date
    DIM_STORE ||--o{ FACT_SALE_ITEM : store
    DIM_PRODUCT ||--o{ FACT_SALE_ITEM : product
```

Amount có thể cộng; unit_price không nên cộng tùy tiện. Đừng trộn một hàng mỗi đơn với một hàng mỗi sản phẩm trong cùng phép đếm. Dimension có thể lưu phiên bản theo thời gian nếu báo cáo cần tên hoặc phân loại tại thời điểm bán.

Hai nhóm có tỷ lệ giao đúng hẹn 1/1 và 1/9: tỷ lệ toàn bộ là 2/10 = 20%, không phải trung bình hai tỷ lệ. Giữ tử và mẫu để tổng hợp đúng. Mẫu bằng 0 phải có chính sách không có dữ liệu.

Nhớ: **grain trước, phép cộng sau**. Câu hỏi: JOIN thêm một bảng nhiều-nhiều có làm tăng tổng doanh thu không? Kiểm tra số dòng và tổng trước/sau JOIN thế nào?
