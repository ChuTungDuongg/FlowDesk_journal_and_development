# Command

**Ý tưởng:** đóng gói một hành động để gọi qua giao diện thống nhất.

```mermaid
classDiagram
    direction LR
    class PauseCommand { +execute() }
    class Clock { +running
+pause() }
    PauseCommand --> Clock : invokes
```

`PauseCommand` đóng gói thao tác; `Clock` là đối tượng nhận và thực hiện việc tạm dừng.

## Khi nào dùng?

Nút điều khiển có thể nhận lệnh tạm dừng mà không biết chi tiết của đồng hồ. Command không tự đảm bảo hoàn tác, lưu bền hay chạy lại an toàn; các khả năng đó phải được thiết kế riêng.

**Liên hệ thực tế.** Django management commands đóng gói tác vụ gọi qua `manage.py`; đây là ví dụ thực tế có nét tương đồng, không mặc định có undo.
 [Tài liệu tham khảo](https://docs.djangoproject.com/en/stable/howto/custom-management-commands/).

## Ví dụ và unit test

Chạy `python vi_du_python/10_command.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/10_command.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class Clock:
    def __init__(self):
        self.running = True

    def pause(self):
        self.running = False


class PauseCommand:
    def __init__(self, clock):
        self.clock = clock

    def execute(self):
        self.clock.pause()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        clock = Clock()
        PauseCommand(clock).execute()
        self.assertFalse(clock.running)


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm lệnh resume, kiểm thử gọi lại và xác định rõ trường hợp lệnh sai trạng thái.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/10_command.py`](bai_tap_nang_cao/10_command.py). Chạy `python bai_tap_nang_cao/10_command.py` từ thư mục mẫu thiết kế.
