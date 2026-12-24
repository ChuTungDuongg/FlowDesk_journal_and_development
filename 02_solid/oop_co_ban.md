# OOP: đối tượng, kế thừa và composition

Một class là khuôn; instance là đối tượng cụ thể. `self` là instance đang nhận lời gọi, còn `__init__` thiết lập trạng thái ban đầu.

**Trước:** lưu tên loài bằng chuỗi và dùng if cho mỗi tiếng kêu, khiến mỗi loài mới cần sửa nơi chọn.

```python
def speak(kind):
    if kind == "dog":
        return "Gâu"
    if kind == "cat":
        return "Meo"
    raise ValueError("Unknown animal")
print(speak("dog"))
```

**Sau:** mỗi loài triển khai speak. Car có Engine là composition, không kế thừa Engine vì ô tô không phải động cơ.

## Mã chạy được

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return f"{self.name}: Gâu"

class Cat(Animal):
    def speak(self):
        return f"{self.name}: Meo"

class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        return self.engine.start()

def demo():
    for animal in [Dog("Milo"), Cat("Mimi")]:
        print(animal.speak())
    print(Car(Engine()).start())

if __name__ == "__main__":
    demo()
```

[File Python](oop_co_ban.py).

## Output

```text
Milo: Gâu
Mimi: Meo
Engine started
```

## Vai trò và cách nhớ

Animal.speak là trừu tượng; Dog/Cat kế thừa và override; cùng lời gọi speak tạo hành vi khác nhau là đa hình. Car đóng gói thao tác khởi động và ủy quyền cho Engine. Dấu `_` là quy ước nội bộ, không phải hàng rào bảo mật.

```mermaid
classDiagram
    direction LR
    Animal <|-- Dog
    Animal <|-- Cat
    Car --> Engine : engine
```

Trace: Dog("Milo") kế thừa __init__, lưu tên vào chính Dog → animal.speak tìm Dog.speak. Car(Engine()) giữ tham chiếu → start gọi engine.start. Thêm loài mới không sửa vòng lặp; thay Engine không sửa Car nếu hợp đồng start giữ nguyên.

Nhớ: **is-a** dùng kế thừa; **has-a** dùng composition. Câu hỏi: self trong Dog.speak là ai? Vì sao Car không kế thừa Engine? Có cần OOP cho một phép cộng đơn giản không?
