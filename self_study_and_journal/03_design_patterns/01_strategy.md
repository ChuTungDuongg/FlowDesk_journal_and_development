# Strategy

## 1. Nhóm và định nghĩa

**Behavioral.** Đóng gói các thuật toán cùng hợp đồng để thay thế linh hoạt.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Thay cách thanh toán tại cửa hàng bằng cách truyền một đối tượng chiến lược. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def checkout(kind, amount):
    if kind == "cash":
        return f"Cash: {amount}"
    if kind == "card":
        return f"Card: {amount}"
    if kind == "momo":
        return f"Momo: {amount}"
    raise ValueError("Unknown method")
print(checkout("cash", 100))
```

[Mã trước chạy được](vi_du_python/01_strategy_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(PaymentStrategy):
    def pay(self, amount):
        return f"Cash: {amount}"

class Card(PaymentStrategy):
    def pay(self, amount):
        return f"Card: {amount}"

class Momo(PaymentStrategy):
    def pay(self, amount):
        return f"Momo: {amount}"

class Shop:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return self.strategy.pay(amount)

def demo():
    shop = Shop(Cash())
    print(shop.checkout(100))
    shop.set_strategy(Card())
    print(shop.checkout(100))
    shop.set_strategy(Momo())
    print(shop.checkout(100))

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/01_strategy.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/01_strategy.py`.

## 6. Vai trò class và method

PaymentStrategy.pay là hợp đồng; Cash, Card, Momo triển khai. Shop giữ strategy, checkout ủy quyền; set_strategy thay đối tượng khi chạy.

## 7. Trace thực thi

Client tạo Cash → Shop(Cash()) giữ tham chiếu trong self.strategy → checkout gọi Cash.pay. Sau set_strategy(Card()), cùng method checkout gọi Card.pay. Đây là đa hình, không phải thay mã method.

## 8. Output thực tế

```text
Cash: 100
Card: 100
Momo: 100
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class PaymentStrategy {
        <<abstract>>
        +pay(amount)
    }
    class Cash {
        +pay(amount)
    }
    class Card {
        +pay(amount)
    }
    class Momo {
        +pay(amount)
    }
    class Shop {
        +strategy
        +__init__(strategy)
        +set_strategy(strategy)
        +checkout(amount)
    }
    PaymentStrategy <|-- Cash
    PaymentStrategy <|-- Card
    PaymentStrategy <|-- Momo
    Shop --> PaymentStrategy : strategy
```

[Hình UML đã render](hinh_minh_hoa/01_strategy_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
PaymentStrategy <|-- Cash
PaymentStrategy <|-- Card
PaymentStrategy <|-- Momo
Shop --> PaymentStrategy : strategy
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm ZaloPay: trước sửa 1 hàm checkout có if; sau thêm 1 class và đổi wiring client, sửa 0 method Shop. OCP cho phép mở rộng; DIP cho Shop phụ thuộc hợp đồng. Nếu chỉ có một cách trả cố định, một hàm thường đủ. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

Python logging cho phép Logger dùng các Handler như StreamHandler và FileHandler để xử lý cùng lời gọi theo cách khác. Đây là liên hệ cơ chế thay thế, không phải toàn bộ logging chỉ là Strategy. [Tài liệu chính thức](https://docs.python.org/3/library/logging.html#handler-objects). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/01_strategy.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Shop giữ PaymentStrategy
  -> Cash / Card / Momo triển khai pay
  -> checkout ủy quyền; set_strategy thay lúc chạy
  -> OCP: thêm ZaloPay, giữ Shop
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
