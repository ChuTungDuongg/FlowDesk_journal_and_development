# State diagram

State diagram thể hiện trạng thái hợp lệ và sự kiện gây chuyển trạng thái. Mỗi mũi tên nên có tên sự kiện; thêm điều kiện bảo vệ hoặc tác động nếu chúng ảnh hưởng hành vi.

```mermaid
stateDiagram-v2
    OPEN --> IN_PROGRESS: tiếp nhận
    OPEN --> RESOLVED: giải quyết trực tiếp
    IN_PROGRESS --> RESOLVED: giải quyết
    RESOLVED --> CLOSED: đóng
```

Theo dự thảo FlowDesk, có thể chuyển từ OPEN sang RESOLVED khi nhật ký thiếu bước trung gian. Thời lượng SLA kết thúc lúc giải quyết, không cộng thêm thời gian chờ đóng. Hình chỉ mô tả trạng thái yêu cầu; trạng thái phiên mô phỏng là một máy trạng thái khác.

Viết bảng trạng thái hiện tại, sự kiện, điều kiện, trạng thái mới và lỗi. Kiểm thử từng chuyển hợp lệ, chuyển không hợp lệ, sự kiện lặp và dữ liệu thiếu mốc thời gian. Đừng âm thầm đoán trạng thái khi dữ liệu không đủ: cần ghi rõ cách phân loại hoặc báo lỗi theo đặc tả.
