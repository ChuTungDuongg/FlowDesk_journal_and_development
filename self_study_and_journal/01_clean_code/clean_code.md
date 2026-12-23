# Clean code: viết để người khác đọc được

Clean code không phải là càng ít dòng càng tốt. Mục tiêu là giúp người đọc hiểu ý định, sửa đúng chỗ và phát hiện lỗi sớm. Bắt đầu bằng tên theo nghiệp vụ: `elapsed_seconds` rõ đơn vị hơn `time`; `is_within_sla` rõ mục đích hơn `check`.

## Tách việc theo lý do thay đổi

Một hàm tính SLA nên nhận thời lượng và ngưỡng rồi trả kết quả. Đọc cơ sở dữ liệu, ghi log và tạo HTTP response là những việc khác. Khi cần thử ranh giới bốn giờ, ta có thể gọi hàm tính trực tiếp mà không dựng database.

```python
def is_within_sla(elapsed_seconds: int, limit_seconds: int) -> bool:
    if elapsed_seconds < 0 or limit_seconds < 0:
        raise ValueError("duration and limit must be non-negative")
    return elapsed_seconds <= limit_seconds
```

Tên có đơn vị giúp tránh so giây với giờ. Điều kiện bằng ngưỡng được tính là đạt; số âm bị từ chối. Một test nên kiểm tra đúng ngưỡng và một giây sau ngưỡng. Hàm này chỉ minh họa phép so sánh; quy tắc đủ điều kiện của FlowDesk còn phụ thuộc trạng thái và dữ liệu thời gian.

## Khi đọc lại

- Hàm có một mục đích dễ gọi tên không? Dữ liệu đầu vào, kết quả và lỗi có rõ không?
- Có nhánh lồng sâu nào có thể trả sớm? Có phép lặp nào thực sự cùng quy tắc, hay chỉ trông giống nhau?
- Test có mô tả hành vi và ca biên thay vì kiểm tra chi tiết nội bộ không?

Đừng tách hàm một dòng một cách máy móc. Một đoạn dài nhưng liền mạch có thể dễ đọc hơn nhiều lớp chuyển tiếp. Comment nên giải thích lý do hoặc ràng buộc không hiển nhiên; nếu chỉ kể lại câu lệnh, hãy cải thiện tên trước.

Mã chạy riêng: [clean_code_example.py](clean_code_example.py).

## Tám thói quen áp dụng khi viết ví dụ

Đây là tám thói quen thực hành được chọn cho bộ ghi chú, không phải một danh sách chuẩn duy nhất của cộng đồng.

1. Đặt tên thể hiện ý định và đơn vị.
2. Giữ mỗi hàm hoặc lớp tập trung vào một trách nhiệm.
3. Giảm lặp khi các đoạn thật sự cùng một quy tắc.
4. Tách phần tính toán khỏi nhập xuất và chi tiết framework.
5. Kiểm tra đầu vào, báo lỗi rõ ràng ở đúng ranh giới.
6. Dùng hợp đồng và kiểu dữ liệu rõ; không tạo trừu tượng khi chưa cần.
7. Viết test cho hành vi, ca biên và trường hợp lỗi.
8. Ghi chú lý do và giới hạn; xóa comment chỉ nhắc lại mã.

Khi luyện tập, hãy thử thay đổi một quy tắc rồi xem cần sửa bao nhiêu nơi. Không áp dụng các nguyên tắc như luật cứng: một ví dụ ngắn có thể chưa cần tách thêm lớp hoặc tạo type riêng.
