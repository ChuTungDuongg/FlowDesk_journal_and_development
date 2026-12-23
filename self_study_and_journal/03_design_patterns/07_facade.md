# Facade

**Ý tưởng:** cung cấp một điểm vào đơn giản cho quy trình nhiều bước.

```mermaid
classDiagram
    direction LR
    class SummaryFacade { +count_requests() int }
    class Repository { +list_ids() list }
    SummaryFacade --> Repository : uses
```

`SummaryFacade` cung cấp thao tác tổng hợp; `Repository` chịu trách nhiệm cung cấp danh sách mã.

## Khi nào dùng?

Một facade đọc dữ liệu và tính số hồ sơ để client không phải phối hợp trực tiếp từng bước. Facade không nên trở thành nơi chứa toàn bộ quy tắc nghiệp vụ.

**Liên hệ thực tế.** Django cung cấp `django.core.mail.send_mail()` như một hàm tiện dụng che bớt chi tiết tạo và gửi email; đây là ví dụ mang tính facade.
 [Tài liệu tham khảo](https://docs.djangoproject.com/en/stable/topics/email/).

## Ví dụ và unit test

Chạy `python vi_du_python/07_facade.py` từ thư mục design patterns. Có thể đọc mã ngay dưới đây hoặc mở [file Python](vi_du_python/07_facade.py). Test so sánh hành vi quan sát được; ví dụ là mô hình học tập, chưa phải mã FlowDesk.

```python
import unittest


class Repository:
    def list_ids(self):
        return ["IT-1", "IT-2"]


class SummaryFacade:
    def __init__(self, repository):
        self.repository = repository

    def count_requests(self):
        return len(self.repository.list_ids())


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            SummaryFacade(Repository()).count_requests(), 2
        )


if __name__ == "__main__":
    unittest.main()
```

## Bài tập nâng cao

Viết fake repository trả danh sách rỗng và một fake báo lỗi; kiểm tra facade xử lý đúng hợp đồng đã chọn.

Lời giải tham khảo và unit test: [`bai_tap_nang_cao/07_facade.py`](bai_tap_nang_cao/07_facade.py). Chạy `python bai_tap_nang_cao/07_facade.py` từ thư mục mẫu thiết kế.
