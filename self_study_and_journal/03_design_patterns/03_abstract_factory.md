# Abstract Factory

**Ý tưởng:** tạo một họ đối tượng tương thích.

```mermaid
classDiagram
    direction LR
    class LightFactory { +button()
+dialog() }
    class DarkFactory { +button()
+dialog() }
    class Render { +render(factory) }
    Render ..> LightFactory : uses
    Render ..> DarkFactory : uses
```

Hai factory trả các sản phẩm cùng họ. `render` là hàm sử dụng factory; trong ví dụ sản phẩm là chuỗi, không phải class riêng.

## Khi nào dùng?

Một màn hình chọn cả nút và hộp thoại cùng giao diện. Dùng khi các đối tượng phải đi cùng bộ; thêm một loại sản phẩm mới sẽ phải đổi mọi factory.

**Liên hệ thực tế.** Trong Python DB-API, connection tạo cursor bằng `connection.cursor()` cho driver tương ứng; đây là ví dụ thực tế về đối tượng tạo sản phẩm tương thích, không phải toàn bộ mẫu GoF.
 [Tài liệu tham khảo](https://peps.python.org/pep-0249/#connection-objects).

## Ví dụ và unit test

Chạy `python vi_du_python/03_abstract_factory.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/03_abstract_factory.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class LightFactory:
    def button(self):
        return "light button"

    def dialog(self):
        return "light dialog"


class DarkFactory:
    def button(self):
        return "dark button"

    def dialog(self):
        return "dark dialog"


def render(factory):
    return factory.button(), factory.dialog()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            render(DarkFactory()), ("dark button", "dark dialog")
        )
        self.assertEqual(render(LightFactory())[0], "light button")


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm một họ giao diện tương phản cao và test cả nút lẫn hộp thoại cùng họ.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/03_abstract_factory.py`](bai_tap_nang_cao/03_abstract_factory.py). Chạy `python bai_tap_nang_cao/03_abstract_factory.py` từ thư mục mẫu thiết kế.
