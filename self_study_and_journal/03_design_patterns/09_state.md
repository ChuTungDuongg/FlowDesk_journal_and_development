# State

**Ý tưởng:** thay hành vi theo trạng thái hiện tại.

```mermaid
classDiagram
    direction LR
    class Open { +transition(event) }
    class InProgress { +transition(event) }
    class Resolved { +transition(event) }
    class Closed { +transition(event) }
    Open --> InProgress : start
    Open --> Resolved : resolve
    InProgress --> Resolved : resolve
    Resolved --> Closed : close
```

Sơ đồ mô tả các class trong lời giải nâng cao; ví dụ ngắn dùng bảng chuyển trạng thái thay vì các class này.

## Khi nào dùng?

Trạng thái quyết định hành động hợp lệ. Ví dụ gọn dùng bảng chuyển thay cho nhiều lớp; khi mỗi trạng thái có hành vi phức tạp, có thể tách thành đối tượng State.

**Liên hệ thực tế.** Trong Django, `TextChoices` giúp khai báo tập giá trị trạng thái; nó không tự thực thi State pattern hay kiểm soát chuyển trạng thái.
 [Tài liệu tham khảo](https://docs.djangoproject.com/en/stable/ref/models/fields/#enumeration-types).

## Ví dụ và unit test

Chạy `python vi_du_python/09_state.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/09_state.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest

TRANSITIONS = {
    ("OPEN", "start"): "IN_PROGRESS",
    ("OPEN", "resolve"): "RESOLVED",
    ("IN_PROGRESS", "resolve"): "RESOLVED",
    ("RESOLVED", "close"): "CLOSED",
}


def transition(state, event):
    try:
        return TRANSITIONS[(state, event)]
    except KeyError:
        raise ValueError("invalid transition") from None


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(transition("OPEN", "resolve"), "RESOLVED")
        with self.assertRaises(ValueError):
            transition("CLOSED", "start")


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Tách các trạng thái thành đối tượng có hành vi riêng; test mọi chuyển hợp lệ và chuyển sai.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/09_state.py`](bai_tap_nang_cao/09_state.py). Chạy `python bai_tap_nang_cao/09_state.py` từ thư mục mẫu thiết kế.
