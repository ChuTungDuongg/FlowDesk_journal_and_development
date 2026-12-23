# SOLID, interface và DI

Đọc vấn đề trước, lần theo self sau, rồi tự viết lại ví dụ trên giấy. SOLID hướng dẫn bảo trì, không bắt buộc thêm lớp ở mọi nơi.

## Interface và OCP

Payment là hợp đồng pay. Cash, Card và Momo là các cách thực hiện; thêm ZaloPay mà không đổi Shop. Nhớ: mở rộng bằng đối tượng mới, giữ ổn định nơi sử dụng.

**Trước:**

```python
def pay(kind):
    if kind == "cash":
        return "Cash"
    if kind == "momo":
        return "Momo"
    raise ValueError("Unknown payment")
print(pay("cash"))
```

**Sau:**

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(Payment):
    def pay(self, amount):
        return f"Cash: {amount}"

class Card(Payment):
    def pay(self, amount):
        return f"Card: {amount}"

class Momo(Payment):
    def pay(self, amount):
        return f"Momo: {amount}"

class ZaloPay(Payment):
    def pay(self, amount):
        return f"ZaloPay: {amount}"

class Shop:
    def __init__(self, payment):
        self.payment = payment

    def checkout(self, amount):
        return self.payment.pay(amount)

if __name__ == "__main__":
    print(Shop(ZaloPay()).checkout(100))
```

[Mã chạy riêng](solid_1.py). Output:

```text
ZaloPay: 100
```

```mermaid
classDiagram
    Payment <|-- Cash
    Payment <|-- Card
    Payment <|-- Momo
    Payment <|-- ZaloPay
    Shop --> Payment
```

Trace: tạo ZaloPay → Shop lưu payment → checkout gọi pay của ZaloPay. Trước sửa hàm chọn; sau thêm một class và cấu hình, không sửa Shop. ABC ngăn tạo Payment thiếu method, nhưng test vẫn cần kiểm tra cam kết hành vi.

**Tự hỏi:** ABC có tự bảo đảm tính đúng của thanh toán không? Khi chỉ có một cách trả, có cần hierarchy không?

## SRP — Single Responsibility

Một lớp có một lý do thay đổi chính. Nhớ nhà hàng: đầu bếp nấu, thu ngân thu tiền, phục vụ mang món.

**Trước:**

```python
class Employee:
    def cook(self): return "Cook"
    def charge(self): return "Charge"
    def serve(self): return "Serve"
print(Employee().cook())
```

**Sau:**

```python
from abc import ABC, abstractmethod

class Chef:
    def cook(self):
        return "Meal ready"

class Cashier:
    def charge(self):
        return "Paid"

class Waiter:
    def serve(self):
        return "Meal served"

if __name__ == "__main__":
    print(Chef().cook())
    print(Cashier().charge())
    print(Waiter().serve())
```

[Mã chạy riêng](solid_2.py). Output:

```text
Meal ready
Paid
Meal served
```

```mermaid
classDiagram
    class Chef { +cook() }
    class Cashier { +charge() }
    class Waiter { +serve() }
```

Trace: client gọi từng vai trò theo quy trình. Đổi cách tính hóa đơn chỉ sửa Cashier; trước Employee chịu cả ba lý do thay đổi. SRP không có nghĩa mỗi lớp chỉ có đúng một method.

**Tự hỏi:** Đổi công thức món ăn có nên sửa Cashier không?

## LSP — Liskov Substitution

Đối tượng con phải giữ cam kết của kiểu cha. Nhớ: chim không đồng nghĩa với chim biết bay.

**Trước:**

```python
class Bird:
    def fly(self): return "Fly"
class Penguin(Bird):
    def fly(self): raise NotImplementedError("Cannot fly")
# Một client đòi mọi Bird bay sẽ hỏng với Penguin.
print(Bird().fly())
```

**Sau:**

```python
from abc import ABC, abstractmethod

class Bird:
    def eat(self):
        return "Eat"

class FlyingBird(Bird):
    def fly(self):
        return "Fly"

class Sparrow(FlyingBird):
    pass

class Penguin(Bird):
    pass

if __name__ == "__main__":
    for bird in [Sparrow(), Penguin()]:
        print(bird.eat())
    print(Sparrow().fly())
```

[Mã chạy riêng](solid_3.py). Output:

```text
Eat
Eat
Fly
```

```mermaid
classDiagram
    Bird <|-- FlyingBird
    FlyingBird <|-- Sparrow
    Bird <|-- Penguin
```

Trace: vòng lặp chỉ yêu cầu eat nên cả hai thay thế Bird được. Client cần fly phải nhận FlyingBird. Sửa mô hình một lần giúp không phải rải if kiểm tra Penguin ở mọi client.

**Tự hỏi:** Vì sao chỉ ghi đúng tên method nhưng ném lỗi bất ngờ vẫn vi phạm hợp đồng?

## ISP — Interface Segregation

Bên dùng chỉ phụ thuộc khả năng mình cần. Nhớ: máy in cơ bản không phải giả vờ quét được.

**Trước:**

```python
class Machine:
    def print_page(self): return "Print"
    def scan(self): raise NotImplementedError
print(Machine().print_page())
```

**Sau:**

```python
from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_page(self):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass

class Copier(ABC):
    @abstractmethod
    def copy(self):
        pass

class BasicPrinter(Printer):
    def print_page(self):
        return "Print"

class MultiFunctionPrinter(Printer, Scanner, Copier):
    def print_page(self):
        return "Print"

    def scan(self):
        return "Scan"

    def copy(self):
        return "Copy"

if __name__ == "__main__":
    print(BasicPrinter().print_page())
    print(MultiFunctionPrinter().scan())
    print(MultiFunctionPrinter().copy())
```

[Mã chạy riêng](solid_4.py). Output:

```text
Print
Scan
Copy
```

```mermaid
classDiagram
    Printer <|-- BasicPrinter
    Printer <|-- MultiFunctionPrinter
    Scanner <|-- MultiFunctionPrinter
    Copier <|-- MultiFunctionPrinter
```

Trace: BasicPrinter chỉ cung cấp hợp đồng in; máy đa năng thực hiện cả ba. Thêm kiểu scanner không buộc sửa BasicPrinter. Tách theo nhu cầu client, không tách interface một cách máy móc.

**Tự hỏi:** Client chỉ in nên khai báo phụ thuộc Printer hay toàn bộ MultiFunctionPrinter?

## DIP và Dependency Injection

DIP chọn hướng phụ thuộc vào hợp đồng; DI là cách đưa đối tượng vào. Nhớ: ChatService nhận provider, không tự chọn hãng.

**Trước:**

```python
class OpenAI:
    def reply(self, text): return "OpenAI: " + text
class ChatService:
    def reply(self, text): return OpenAI().reply(text)
print(ChatService().reply("Hi"))
```

**Sau:**

```python
from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def reply(self, text):
        pass

class OpenAI(LLMProvider):
    def reply(self, text):
        return "OpenAI mock: " + text

class Claude(LLMProvider):
    def reply(self, text):
        return "Claude mock: " + text

class ChatService:
    def __init__(self, provider):
        self.provider = provider

    def reply(self, text):
        return self.provider.reply(text)

if __name__ == "__main__":
    print(ChatService(OpenAI()).reply("Hi"))
    print(ChatService(Claude()).reply("Hi"))
```

[Mã chạy riêng](solid_5.py). Output:

```text
OpenAI mock: Hi
Claude mock: Hi
```

```mermaid
classDiagram
    LLMProvider <|-- OpenAI
    LLMProvider <|-- Claude
    ChatService --> LLMProvider : provider
```

Trace: client tạo Claude → constructor nhận provider → self.provider = provider lưu tham chiếu vào service hiện tại, không sao chép và không gọi API → reply ủy quyền cho Claude.reply. Đổi provider chỉ sửa wiring, sửa 0 method ChatService. Các class chỉ mô phỏng, không gọi dịch vụ mạng. DI không tự động đảm bảo DIP nếu vẫn phụ thuộc kiểu cụ thể.

**Tự hỏi:** provider và self.provider khác nhau về phạm vi sống thế nào? Có cần DI container để dùng DI không?
