# State diagram

State diagram thể hiện trạng thái hợp lệ và sự kiện gây chuyển trạng thái. Mỗi mũi tên nên có tên sự kiện; thêm điều kiện bảo vệ hoặc tác động nếu chúng ảnh hưởng hành vi.

```mermaid
stateDiagram-v2
    NEW --> PAID: thanh toán
    PAID --> SHIPPED: gửi hàng
    SHIPPED --> DELIVERED: nhận hàng
```

Ví dụ cửa hàng: NEW → PAID → SHIPPED → DELIVERED. Không cho NEW nhảy thẳng sang SHIPPED nếu quy tắc yêu cầu thanh toán trước.

Viết bảng trạng thái hiện tại, sự kiện, điều kiện, trạng thái mới và lỗi. Kiểm thử từng chuyển hợp lệ, chuyển không hợp lệ, sự kiện lặp và dữ liệu thiếu mốc thời gian. Đừng âm thầm đoán trạng thái khi dữ liệu không đủ: cần ghi rõ cách phân loại hoặc báo lỗi theo đặc tả.

## Ôn vấn đáp

Hãy vẽ lại ví dụ trên giấy, giải thích từng quan hệ và nêu một trường hợp lỗi. Khi thêm một yêu cầu mới, phần nào của tài liệu cần đổi?
