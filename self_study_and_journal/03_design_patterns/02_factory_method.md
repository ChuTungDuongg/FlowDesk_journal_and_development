# Factory Method

**Ý tưởng:** để lớp con quyết định tạo loại đối tượng nào.

```mermaid
classDiagram
    direction LR
    class Creator { +create_message()
+notify(text) }
    class EmailCreator { +create_message() }
    class EmailMessage { +format(text) }
    Creator <|-- EmailCreator
    EmailCreator ..> EmailMessage : creates
```

`Creator` định nghĩa quy trình; `EmailCreator` chọn sản phẩm `EmailMessage`, đối tượng chịu trách nhiệm định dạng.

## Khi nào dùng?

Một bộ tạo thông báo cung cấp quy trình chung, còn lớp con chọn sản phẩm. Dùng khi việc tạo có biến thể gắn với hệ phân cấp; tránh dùng nếu một hàm khởi tạo đã đủ rõ.

**Liên hệ thực tế.** Trong Django class-based views, `View.as_view()` tạo callable cho view; đây là ví dụ về cơ chế tạo đối tượng của framework, không đồng nhất hoàn toàn với mẫu GoF dưới đây.
 [Tài liệu tham khảo](https://docs.djangoproject.com/en/stable/topics/class-based-views/intro/).

## Ví dụ và unit test

Chạy `python vi_du_python/02_factory_method.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/02_factory_method.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class Creator:
    def create_message(self):
        raise NotImplementedError

    def notify(self, text):
        return self.create_message().format(text)


class EmailMessage:
    def format(self, text):
        return "Email: " + text


class EmailCreator(Creator):
    def create_message(self):
        return EmailMessage()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(EmailCreator().notify("Trễ"), "Email: Trễ")


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm SmsCreator, kiểm tra cả hai sản phẩm và đảm bảo quy trình notify không cần sửa.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/02_factory_method.py`](bai_tap_nang_cao/02_factory_method.py). Chạy `python bai_tap_nang_cao/02_factory_method.py` từ thư mục mẫu thiết kế.
