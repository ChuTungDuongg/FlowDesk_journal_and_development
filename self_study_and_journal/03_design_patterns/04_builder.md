# Builder

**Ý tưởng:** tạo đối tượng từng bước với đầu vào tùy chọn.

```mermaid
classDiagram
    direction LR
    class ReportBuilder { +period
+limit
+for_period(period)
+with_limit(limit)
+build() }
    class Report { <<tuple>> }
    ReportBuilder ..> Report : builds
```

`ReportBuilder` giữ cấu hình tạm; `build` kiểm tra rồi tạo một tuple báo cáo. `Report` trên hình biểu diễn giá trị trả về, không phải class trong mã.

## Khi nào dùng?

Báo cáo có kỳ và ngưỡng; builder kiểm tra điều kiện trước khi tạo. Khi đối tượng ít trường, dataclass hoặc hàm có tham số đặt tên thường dễ hiểu hơn.

**Liên hệ thực tế.** Trong SQLAlchemy, các phương thức như `select(...).where(...)` xây dựng biểu thức truy vấn theo từng bước; đó là cách dùng tương tự builder.
 [Tài liệu tham khảo](https://docs.sqlalchemy.org/en/20/tutorial/data_select.html).

## Ví dụ và unit test

Chạy `python vi_du_python/04_builder.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/04_builder.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class ReportBuilder:
    def __init__(self):
        self.period = None
        self.limit = None

    def for_period(self, period):
        self.period = period
        return self

    def with_limit(self, limit):
        self.limit = limit
        return self

    def build(self):
        if not self.period or self.limit is None:
            raise ValueError("missing fields")
        return (self.period, self.limit)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            ReportBuilder().for_period("week").with_limit(4).build(),
            ("week", 4),
        )
        with self.assertRaises(ValueError):
            ReportBuilder().build()


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Thêm kiểm tra ngưỡng không âm và test thiếu kỳ, thiếu ngưỡng, cùng ngưỡng bằng 0.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/04_builder.py`](bai_tap_nang_cao/04_builder.py). Chạy `python bai_tap_nang_cao/04_builder.py` từ thư mục mẫu thiết kế.
