# Ôn OOP bằng Python

OOP tổ chức chương trình quanh đối tượng có dữ liệu và hành vi. Một lớp mô tả cách tạo đối tượng; mỗi instance có trạng thái riêng. Trong Python, `__init__` thiết lập trạng thái ban đầu và `self` là đối tượng đang nhận lời gọi phương thức.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError

class Dog(Animal):
    def speak(self):
        return f"{self.name}: gau gau"

assert Dog("Milo").speak() == "Milo: gau gau"
```

## Bốn ý thường gặp

- **Đóng gói:** giữ dữ liệu và quy tắc thao tác gần nhau, công bố cách dùng rõ ràng. Dấu gạch dưới trong Python là quy ước nội bộ, không phải bảo mật tuyệt đối.
- **Trừu tượng:** cung cấp hành vi cần dùng, che bớt chi tiết. `abc.ABC` và `@abstractmethod` có thể diễn đạt hợp đồng nếu cần.
- **Kế thừa:** lớp con tái sử dụng hoặc chuyên biệt hóa lớp cha. Chỉ dùng khi quan hệ thay thế có ý nghĩa; ghép đối tượng bằng composition thường linh hoạt hơn.
- **Đa hình:** cùng gọi `speak()` trên các đối tượng có hành vi tương ứng. Python cũng hỗ trợ duck typing, không bắt buộc chung lớp cha.

Thực hành: thêm `Cat`, đưa cả hai con vật vào danh sách và kiểm tra kết quả từng lời gọi. Sau đó thử truyền một đối tượng không có `speak()` để quan sát lỗi. Tránh kế thừa chỉ để dùng chung vài dòng mã.

Mã chạy riêng: [oop_example.py](oop_example.py).
