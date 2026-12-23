# Bảng fact và dimension

Trong mô hình phân tích, **fact** lưu phép đo hoặc sự kiện có thể tổng hợp; **dimension** mô tả góc nhìn như thời gian, phòng ban hoặc loại yêu cầu. Trước tiên phải chốt *grain*: một hàng fact đại diện chính xác cho điều gì.

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_RESOLVED_REQUEST : date
    DIM_DEPARTMENT ||--o{ FACT_RESOLVED_REQUEST : department
    DIM_REQUEST_TYPE ||--o{ FACT_RESOLVED_REQUEST : type
```

Fact có thể chứa khóa đến các dimension, `elapsed_seconds` và cờ đạt theo một chính sách đã xác định. Dimension phòng lưu mã và tên để lọc, nhóm. Cần làm rõ một hàng cho mỗi yêu cầu hay mỗi lần so sánh chính sách: hai grain khác nhau không được trộn trong cùng phép đếm.

## Lưu ý khi tính

Tổng thời lượng cộng được, nhưng tỷ lệ đạt không nên cộng trung bình tùy tiện. Hãy tính `số đạt / số đủ điều kiện` từ tử và mẫu, và trả trạng thái không có dữ liệu khi mẫu bằng 0. Chọn rõ lịch sử tên phòng: ghi đè tên hiện tại hoặc lưu phiên bản có hiệu lực; mỗi cách trả lời câu hỏi khác nhau.

Thực hành: tạo năm yêu cầu đủ điều kiện với thời lượng 2, 4, 6, 8, 9 giờ. Với ngưỡng 8 giờ có 4/5 đạt, với 4 giờ có 2/5 đạt. Một yêu cầu chưa giải quyết được ghi nhận riêng, không tự thêm vào mẫu số.
