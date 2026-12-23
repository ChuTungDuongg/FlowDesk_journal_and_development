# Factory Method

## 1. Nhóm và định nghĩa

**Creational.** Khai báo phương thức tạo sản phẩm ở lớp cha và để lớp con chọn sản phẩm.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Nhà máy ô tô và xe máy dùng chung quy trình chạy thử, nhưng tạo sản phẩm khác nhau. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def test_vehicle(kind):
    if kind == "car":
        return "Car drives"
    if kind == "motorbike":
        return "Motorbike drives"
    raise ValueError("Unknown vehicle")
print(test_vehicle("car"))
```

[Mã trước chạy được](vi_du_python/02_factory_method_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def drive(self):
        pass

class Car(Vehicle):
    def drive(self):
        return "Car drives"

class Motorbike(Vehicle):
    def drive(self):
        return "Motorbike drives"

class Factory(ABC):
    @abstractmethod
    def create(self):
        pass

    def test_vehicle(self):
        vehicle = self.create()
        return vehicle.drive()

class CarFactory(Factory):
    def create(self):
        return Car()

class MotorbikeFactory(Factory):
    def create(self):
        return Motorbike()

def demo():
    print(CarFactory().test_vehicle())
    print(MotorbikeFactory().test_vehicle())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/02_factory_method.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/02_factory_method.py`.

## 6. Vai trò class và method

Vehicle.drive là hợp đồng sản phẩm; Car và Motorbike thực hiện. Factory.create là factory method; test_vehicle là quy trình chung. Hai factory con chọn sản phẩm.

## 7. Trace thực thi

Client tạo CarFactory → Python tìm test_vehicle ở Factory → self vẫn là instance CarFactory → self.create được tra theo kiểu thực của self, nên gọi CarFactory.create → nhận Car → vehicle.drive gọi Car.drive. Kế thừa method không biến self thành Factory. Simple Factory thường là create(kind) có if; Factory Method ở đây dùng override và đa hình.

## 8. Output thực tế

```text
Car drives
Motorbike drives
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Vehicle {
        <<abstract>>
        +drive()
    }
    class Car {
        +drive()
    }
    class Motorbike {
        +drive()
    }
    class Factory {
        <<abstract>>
        +create()
        +test_vehicle()
    }
    class CarFactory {
        +create()
    }
    class MotorbikeFactory {
        +create()
    }
    Vehicle <|-- Car
    Vehicle <|-- Motorbike
    Factory <|-- CarFactory
    Factory <|-- MotorbikeFactory
    Factory ..> Vehicle : creates
    CarFactory ..> Car
    MotorbikeFactory ..> Motorbike
```

[Hình UML đã render](hinh_minh_hoa/02_factory_method_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
Vehicle <|-- Car
Vehicle <|-- Motorbike
Factory <|-- CarFactory
Factory <|-- MotorbikeFactory
Factory ..> Vehicle : creates
CarFactory ..> Car
MotorbikeFactory ..> Motorbike
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm Bus: trước sửa 1 hàm chọn loại; sau thêm Bus và BusFactory, đổi wiring, sửa 0 method Factory.test_vehicle. OCP mở rộng creator; LSP giữ hợp đồng drive. Chỉ dùng khi quy trình chung cần sản phẩm thay thế; tạo trực tiếp thường đủ cho một loại xe. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

DbProviderFactory trong .NET có các factory method như CreateConnection do provider cụ thể triển khai. [Tài liệu chính thức](https://learn.microsoft.com/en-us/dotnet/api/system.data.common.dbproviderfactory). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/02_factory_method.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Factory giữ test_vehicle
  -> self.create gọi override của factory con
  -> CarFactory tạo Car; MotorbikeFactory tạo Motorbike
  -> Simple Factory chọn bằng tham số và if
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
