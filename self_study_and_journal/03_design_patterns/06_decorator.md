# Decorator

## 1. Nhóm và định nghĩa

**Structural.** Bọc đối tượng theo cùng hợp đồng để bổ sung hành vi có thể kết hợp.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Bọc cà phê để thêm sữa hoặc đường và cộng giá. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def price(milk, sugar):
    total = 20
    if milk:
        total += 5
    if sugar:
        total += 2
    return total
print(price(True, True))
```

[Mã trước chạy được](vi_du_python/06_decorator_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass

class BasicCoffee(Coffee):
    def cost(self):
        return 20

class MilkDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 5

class SugarDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 2

def demo():
    coffee = SugarDecorator(MilkDecorator(BasicCoffee()))
    print(coffee.cost())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/06_decorator.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/06_decorator.py`.

## 6. Vai trò class và method

Coffee.cost là hợp đồng chung. BasicCoffee cung cấp giá gốc. Hai decorator cũng là Coffee, giữ một Coffee bên trong và cộng phần giá của mình. Giá minh họa tính theo nghìn đồng.

## 7. Trace thực thi

Client gọi Sugar.cost → Milk.cost → BasicCoffee.cost trả 20 → Milk cộng 5 thành 25 → Sugar cộng 2 thành 27.

## 8. Output thực tế

```text
27
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Coffee {
        <<abstract>>
        +cost()
    }
    class BasicCoffee {
        +cost()
    }
    class MilkDecorator {
        +coffee
        +__init__(coffee)
        +cost()
    }
    class SugarDecorator {
        +coffee
        +__init__(coffee)
        +cost()
    }
    Coffee <|-- BasicCoffee
    Coffee <|-- MilkDecorator
    Coffee <|-- SugarDecorator
    MilkDecorator --> Coffee : wraps
    SugarDecorator --> Coffee : wraps
```

[Hình UML đã render](hinh_minh_hoa/06_decorator_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
Coffee <|-- BasicCoffee
Coffee <|-- MilkDecorator
Coffee <|-- SugarDecorator
MilkDecorator --> Coffee : wraps
SugarDecorator --> Coffee : wraps
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm caramel: trước sửa 1 hàm giá và tham số; sau thêm 1 decorator và bọc ở client, sửa 0 class cũ. OCP mở rộng hành vi, LSP giữ hợp đồng Coffee. Nếu chỉ cộng giá topping, danh sách giá thường đơn giản hơn nhiều lớp. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

.NET BufferedStream kế thừa Stream và bọc một Stream khác để thêm bộ đệm, giữ hợp đồng đọc/ghi. [Tài liệu chính thức](https://learn.microsoft.com/en-us/dotnet/api/system.io.bufferedstream). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/06_decorator.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Coffee là hợp đồng cost
  -> BasicCoffee giá gốc
  -> Milk rồi Sugar bọc và cộng giá
  -> Mọi lớp bọc vẫn là Coffee
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
