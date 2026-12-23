# Decorator

**Ý tưởng:** thêm hành vi bằng cách bọc đối tượng hoặc hàm.

```mermaid
classDiagram
    direction LR
    class Counted { <<function>>
+counted(fn) }
    class Wrapped { <<function>>
+calls }
    class Add { <<function>>
+add(a, b) }
    Counted ..> Wrapped : creates
    Wrapped ..> Add : invokes
```

`counted` tạo hàm bọc `wrapped`; hàm bọc đếm số lần gọi rồi chuyển tiếp cho `add`. Các ô biểu diễn hàm, không phải class Python.

## Khi nào dùng?

Bọc hàm tính bằng bộ đếm lần gọi mà không sửa hàm gốc. Thứ tự nhiều lớp bọc có thể thay đổi hành vi; tránh giấu tác dụng phụ khó theo dõi.

**Liên hệ thực tế.** Python hỗ trợ cú pháp `@decorator`, được FastAPI dùng trong các khai báo như `@app.get(...)`; một decorator Python không nhất thiết là Decorator theo cấu trúc GoF.
 [Tài liệu tham khảo](https://fastapi.tiangolo.com/tutorial/first-steps/).

## Ví dụ và unit test

Chạy `python vi_du_python/06_decorator.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/06_decorator.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


def counted(fn):
    def wrapped(*args, **kwargs):
        wrapped.calls += 1
        return fn(*args, **kwargs)

    wrapped.calls = 0
    return wrapped


@counted
def add(a, b):
    return a + b


class TestExample(unittest.TestCase):
    def test_behavior(self):
        add.calls = 0
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add.calls, 1)


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Dùng functools.wraps để giữ metadata, rồi test tên hàm và hành vi khi hàm gốc báo lỗi.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/06_decorator.py`](bai_tap_nang_cao/06_decorator.py). Chạy `python bai_tap_nang_cao/06_decorator.py` từ thư mục mẫu thiết kế.
