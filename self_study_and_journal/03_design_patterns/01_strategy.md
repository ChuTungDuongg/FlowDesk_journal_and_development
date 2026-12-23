# Strategy

**Ý tưởng:** thay thuật toán mà không sửa nơi sử dụng.

```mermaid
classDiagram
    direction LR
    class PolicyModule {
        +within_limit(hours, limit) bool
        +evaluate(hours, rule) bool
    }
    class P4Rule { +__call__(hours) bool }
    class P8Rule { +__call__(hours) bool }
    PolicyModule ..> P4Rule : invokes
    PolicyModule ..> P8Rule : invokes
```

`evaluate` là hàm gọi; `p4` và `p8` là hai hàm chiến lược. Sơ đồ dùng ô lớp để biểu diễn vai trò callable, không hàm ý mã tạo hai class.

## Khi nào dùng?

Đánh giá một thời lượng theo P8 hoặc P4. Khi có nhiều quy tắc thực sự, truyền hàm tính phù hợp vào bộ đánh giá; nếu chỉ có một phép so sánh, một hàm thường đơn giản hơn.

**Liên hệ thực tế.** Trong Python, `sorted(..., key=...)` nhận một hàm quy định cách sắp xếp; đó là một ví dụ thực tế của việc truyền chiến lược, không phải framework riêng của FlowDesk.
 [Tài liệu tham khảo](https://docs.python.org/3/howto/sorting.html#key-functions).

## Ví dụ và unit test

Chạy `python vi_du_python/01_strategy.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/01_strategy.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


def within_limit(hours, limit):
    return hours <= limit


def evaluate(hours, rule):
    return rule(hours)


p4 = lambda hours: within_limit(hours, 4)
p8 = lambda hours: within_limit(hours, 8)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertFalse(evaluate(6, p4))
        self.assertTrue(evaluate(6, p8))


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm chiến lược tính theo giây, từ chối số âm và kiểm thử đúng ngưỡng, vượt một giây cùng đầu vào lỗi.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/01_strategy.py`](bai_tap_nang_cao/01_strategy.py). Chạy `python bai_tap_nang_cao/01_strategy.py` từ thư mục mẫu thiết kế.
