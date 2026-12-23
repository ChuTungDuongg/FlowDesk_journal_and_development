# Observer

**Ý tưởng:** thông báo thay đổi tới nhiều bên đăng ký.

```mermaid
classDiagram
    direction LR
    class Publisher { +subscribe(listener)
+publish(event) }
    class Listener { <<callable>>
+__call__(event) }
    Publisher o--> Listener : notifies
```

`Publisher` giữ danh sách listener; mỗi listener là callable nhận sự kiện. Ví dụ dùng `list.append` làm listener.

## Khi nào dùng?

Khi trạng thái đổi, các subscriber nhận sự kiện. Đăng ký và hủy đăng ký rõ ràng để tránh giữ tham chiếu lâu; quy định cách xử lý lỗi và thứ tự nếu chúng quan trọng.

**Liên hệ thực tế.** Django signals cho phép receiver đăng ký xử lý một số sự kiện. Tài liệu Django lưu ý signals có thể làm luồng khó hiểu; gọi trực tiếp thường dễ đọc hơn khi cả hai phần thuộc cùng ứng dụng.
 [Tài liệu tham khảo](https://docs.djangoproject.com/en/stable/topics/signals/).

## Ví dụ và unit test

Chạy `python vi_du_python/08_observer.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/08_observer.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class Publisher:
    def __init__(self):
        self.listeners = []

    def subscribe(self, listener):
        self.listeners.append(listener)

    def publish(self, event):
        for listener in self.listeners:
            listener(event)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        seen = []
        pub = Publisher()
        pub.subscribe(seen.append)
        pub.publish("resolved")
        self.assertEqual(seen, ["resolved"])


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm unsubscribe; test hai subscriber, hủy một subscriber và quy định điều gì xảy ra khi callback báo lỗi.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/08_observer.py`](bai_tap_nang_cao/08_observer.py). Chạy `python bai_tap_nang_cao/08_observer.py` từ thư mục mẫu thiết kế.
