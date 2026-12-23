# Chuẩn hóa dữ liệu

Chuẩn hóa tổ chức dữ liệu để một sự thật không bị cập nhật ở nhiều nơi. Nếu mỗi yêu cầu lưu tên phòng lặp lại, đổi tên phòng có thể khiến các hàng mâu thuẫn. Tách `Department(id, name)` và `Request(id, department_id)` để một tên có một nơi quản lý.

## Ba mức thường gặp

- **1NF:** mỗi ô chứa một giá trị theo miền dữ liệu, mỗi hàng nhận diện được; tránh cột `assignee1`, `assignee2` lặp vô hạn.
- **2NF:** đã đạt 1NF và thuộc tính không khóa phụ thuộc đầy đủ vào mỗi khóa ứng viên, không chỉ một phần của khóa ghép. Ví dụ, trong bảng `(request_id, tag_id)`, tên tag phụ thuộc `tag_id`, nên đặt ở bảng Tag.
- **3NF:** đã đạt 2NF và tránh phụ thuộc bắc cầu của thuộc tính không khóa vào khóa. Tên phòng phụ thuộc mã phòng, không trực tiếp phụ thuộc mã yêu cầu.

Khóa ngoại bảo vệ quan hệ; `NOT NULL`, `UNIQUE` và `CHECK` thể hiện thêm ràng buộc. Xác định nghiệp vụ trước khi tạo constraint: một yêu cầu có nhất thiết thuộc đúng một phòng hay có thể chuyển phòng? Nếu cần lịch sử chuyển, lưu quan hệ có hiệu lực theo thời gian thay vì ghi đè.

## Kiểm tra

Thử đổi tên một phòng, xóa một phòng đang có yêu cầu và thêm mã phòng không tồn tại. Quan sát ràng buộc và chọn hành vi xóa có chủ đích. Chuẩn hóa giúp tránh bất nhất nhưng có thể cần nhiều phép JOIN; hãy đo truy vấn trước khi tối ưu.
