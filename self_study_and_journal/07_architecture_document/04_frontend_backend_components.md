# Tài liệu component frontend và backend

Một component nên có tên, trách nhiệm, hợp đồng và phụ thuộc. Sơ đồ hữu ích nhất khi giúp một người tìm ra nơi thay đổi hoặc hiểu dữ liệu đi qua đâu; danh sách tất cả file hiếm khi làm được điều đó.

## Frontend

Ví dụ màn hình danh sách đơn hàng gồm bộ lọc, thẻ tổng hợp và danh sách đơn hàng. Ghi nguồn dữ liệu, trạng thái loading/rỗng/lỗi, thời điểm cập nhật và hành vi khi chọn một mục. Phân biệt component trình bày với nơi lấy dữ liệu khi điều đó giúp tái sử dụng và kiểm thử.

## Backend

Một endpoint nhận đơn hàng, xác thực rồi gọi use case. Use case phối hợp quy tắc và cổng dữ liệu; adapter nói chuyện với kho. Ghi hợp đồng giữa các phần, quyền sở hữu dữ liệu và lỗi có thể trả về. Với FlowDesk, các thành phần này hiện là thiết kế dự kiến.

Khi review, đi theo một thao tác từ giao diện tới API và ngược lại. Kiểm tra ai xác định trạng thái rỗng, ai chịu trách nhiệm chuyển lỗi, và UI có hiển thị dữ liệu cũ khi mất kết nối hay không. Không để frontend tự tính một quy tắc nghiệp vụ quan trọng khác với backend.

## Ôn vấn đáp

Vẽ thao tác chọn đơn hàng từ UI tới API rồi trả về. Nơi nào quyết định quyền đọc? Khi API lỗi, UI hiển thị gì?
