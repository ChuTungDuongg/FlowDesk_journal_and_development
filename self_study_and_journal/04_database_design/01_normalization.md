# Chuẩn hóa dữ liệu

Một cửa hàng lưu tên khách ở mọi đơn hàng. Khi khách đổi tên, cập nhật thiếu một hàng sẽ gây mâu thuẫn. Tách Customer(id, name) và Order(id, customer_id) để thông tin khách có một nguồn quản lý.

- **1NF:** mỗi thuộc tính chứa một giá trị theo miền, không dùng product1, product2 để biểu diễn danh sách có độ dài thay đổi.
- **2NF:** đạt 1NF; thuộc tính không khóa phụ thuộc đầy đủ vào khóa ứng viên. Ở OrderItem(order_id, product_id), tên sản phẩm chỉ phụ thuộc product_id nên đặt ở Product.
- **3NF:** đạt 2NF và tránh phụ thuộc bắc cầu không phù hợp. Trong Order, customer_id xác định tên khách; tên khách thuộc Customer. Phát biểu hình thức: với mỗi phụ thuộc không tầm thường X → A, X là siêu khóa hoặc A là thuộc tính khóa.

Địa chỉ giao hàng chốt tại lúc đặt có thể là một sự thật lịch sử khác địa chỉ hiện tại của khách: lưu bản chụp không nhất thiết là lỗi chuẩn hóa. Phải xác định ý nghĩa dữ liệu trước.

Khóa ngoại, UNIQUE, NOT NULL và CHECK bảo vệ các ràng buộc tương ứng. Thử thêm đơn có customer_id không tồn tại và xóa khách còn đơn để quyết định hành vi. JOIN nhiều hơn có thể làm truy vấn phức tạp; đo trước khi tối ưu.

Nhớ: **một sự thật, một nơi quản lý**. Câu hỏi: vì sao tên sản phẩm không thuộc OrderItem? Nếu cần giữ giá lúc bán thì giá đó thuộc đâu?
