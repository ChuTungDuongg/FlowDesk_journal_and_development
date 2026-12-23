# Adapter

**Ý tưởng:** chuyển hợp đồng của một đối tượng sang hợp đồng bên dùng cần.

```mermaid
classDiagram
    direction LR
    class LegacyClock { +minutes() int }
    class SecondsAdapter { +elapsed_seconds() int }
    SecondsAdapter --> LegacyClock : wraps
```

`LegacyClock` cung cấp phút; `SecondsAdapter` bọc nguồn cũ và đổi sang giây cho bên dùng.

## Khi nào dùng?

API cũ trả thời lượng theo phút, nhưng quy tắc cần giây. Adapter chuyển đổi tại ranh giới, giúp nghiệp vụ không phụ thuộc tên phương thức cũ.

**Liên hệ thực tế.** Trong Python, `io.TextIOWrapper` bọc một luồng nhị phân để cung cấp giao diện đọc/ghi văn bản; đây là ví dụ adapter trong thư viện chuẩn.
 [Tài liệu tham khảo](https://docs.python.org/3/library/io.html#io.TextIOWrapper).

## Ví dụ và unit test

Chạy `python vi_du_python/05_adapter.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/05_adapter.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class LegacyClock:
    def minutes(self):
        return 90


class SecondsAdapter:
    def __init__(self, legacy):
        self.legacy = legacy

    def elapsed_seconds(self):
        return self.legacy.minutes() * 60


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            SecondsAdapter(LegacyClock()).elapsed_seconds(), 5400
        )


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thay nguồn cũ bằng fake trả số phút không hợp lệ; quy định cách báo lỗi và viết test.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/05_adapter.py`](bai_tap_nang_cao/05_adapter.py). Chạy `python bai_tap_nang_cao/05_adapter.py` từ thư mục mẫu thiết kế.
