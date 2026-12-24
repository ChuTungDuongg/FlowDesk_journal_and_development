# Đề luyện code giấy: 30 bài điền chỗ trống

Mỗi pattern có ba tình huống. Mỗi ô B1, B2... điền bằng một biểu thức hoặc một dòng lệnh. Viết tay trước, rồi gõ lại vào file Python để chạy.


## 01. Strategy · Thanh toán

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.

File: 01_strategy/01.py

```python
from abc import ABC, abstractmethod

class PaymentStrategy(__________):  # B1
    __________  # B2
    def apply(self, amount: int) -> str:
        raise NotImplementedError

class Cash(PaymentStrategy):
    def apply(self, amount: int) -> str:
        __________  # B3

class Card(PaymentStrategy):
    def apply(self, amount: int) -> str:
        __________  # B4

class Shop:
    def __init__(self, strategy: PaymentStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy) -> None:
        __________  # B5

    def run(self, amount: int) -> str:
        __________  # B6

if __name__ == "__main__":
    context = Shop(Cash())
    print(context.run(100))
    context.set_strategy(Card())
    print(context.run(100))
```

Output mong đợi

```text
Cash: 100
Card: 100
```

## 02. Strategy · Giảm giá

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.

File: 01_strategy/02.py

```python
from abc import ABC, abstractmethod

class Discount(__________):  # B1
    __________  # B2
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class TenPercent(Discount):
    def apply(self, amount: int) -> int:
        __________  # B3

class TwentyOff(Discount):
    def apply(self, amount: int) -> int:
        __________  # B4

class Checkout:
    def __init__(self, strategy: Discount) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: Discount) -> None:
        __________  # B5

    def run(self, amount: int) -> int:
        __________  # B6

if __name__ == "__main__":
    context = Checkout(TenPercent())
    print(context.run(100))
    context.set_strategy(TwentyOff())
    print(context.run(100))
```

Output mong đợi

```text
90
80
```

## 03. Strategy · Phí giao hàng

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.

File: 01_strategy/03.py

```python
from abc import ABC, abstractmethod

class ShippingStrategy(__________):  # B1
    __________  # B2
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class Standard(ShippingStrategy):
    def apply(self, amount: int) -> int:
        __________  # B3

class Express(ShippingStrategy):
    def apply(self, amount: int) -> int:
        __________  # B4

class ShippingQuote:
    def __init__(self, strategy: ShippingStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy) -> None:
        __________  # B5

    def run(self, amount: int) -> int:
        __________  # B6

if __name__ == "__main__":
    context = ShippingQuote(Standard())
    print(context.run(100))
    context.set_strategy(Express())
    print(context.run(100))
```

Output mong đợi

```text
120
150
```

## 04. Factory Method · Giao hàng đường bộ và đường biển

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.

File: 02_factory_method/01.py

```python
from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class Truck(Transport):
    def work(self) -> str:
        return "Road delivery"

class Ship(Transport):
    def work(self) -> str:
        return "Sea delivery"

class Logistics(ABC):
    __________  # B1
    def create(self) -> Transport:
        raise NotImplementedError

    def run(self) -> str:
        product = __________  # B2
        return __________  # B3

class RoadLogistics(Logistics):
    def create(self) -> Transport:
        return __________  # B4

class SeaLogistics(__________):  # B5
    def create(self) -> Transport:
        return __________  # B6

if __name__ == "__main__":
    print(RoadLogistics().run())
    print(SeaLogistics().run())
```

Output mong đợi

```text
Road delivery
Sea delivery
```

## 05. Factory Method · Đọc PDF và văn bản

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.

File: 02_factory_method/02.py

```python
from abc import ABC, abstractmethod

class Reader(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class PdfReader(Reader):
    def work(self) -> str:
        return "PDF content"

class TextReader(Reader):
    def work(self) -> str:
        return "Text content"

class Importer(ABC):
    __________  # B1
    def create(self) -> Reader:
        raise NotImplementedError

    def run(self) -> str:
        product = __________  # B2
        return __________  # B3

class PdfImporter(Importer):
    def create(self) -> Reader:
        return __________  # B4

class TextImporter(__________):  # B5
    def create(self) -> Reader:
        return __________  # B6

if __name__ == "__main__":
    print(PdfImporter().run())
    print(TextImporter().run())
```

Output mong đợi

```text
PDF content
Text content
```

## 06. Factory Method · Gửi thông báo

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.

File: 02_factory_method/03.py

```python
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class Email(Notifier):
    def work(self) -> str:
        return "Email sent"

class Sms(Notifier):
    def work(self) -> str:
        return "SMS sent"

class NotificationJob(ABC):
    __________  # B1
    def create(self) -> Notifier:
        raise NotImplementedError

    def run(self) -> str:
        product = __________  # B2
        return __________  # B3

class EmailJob(NotificationJob):
    def create(self) -> Notifier:
        return __________  # B4

class SmsJob(__________):  # B5
    def create(self) -> Notifier:
        return __________  # B6

if __name__ == "__main__":
    print(EmailJob().run())
    print(SmsJob().run())
```

Output mong đợi

```text
Email sent
SMS sent
```

## 07. Abstract Factory · Bộ giao diện sáng và tối

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.

File: 03_abstract_factory/01.py

```python
from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class DarkButton(Button):
    def render(self) -> str:
        return "Dark button"

class DarkCheckbox(Checkbox):
    def render(self) -> str:
        return "Dark checkbox"

class LightButton(Button):
    def render(self) -> str:
        return "Light button"

class LightCheckbox(Checkbox):
    def render(self) -> str:
        return "Light checkbox"

class ThemeFactory(ABC):
    @abstractmethod
    def first(self) -> Button:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Checkbox:
        raise NotImplementedError

class DarkTheme(__________):  # B1
    def first(self) -> Button:
        return __________  # B2

    def second(self) -> Checkbox:
        return __________  # B3

class LightTheme(ThemeFactory):
    def first(self) -> Button:
        return __________  # B4

    def second(self) -> Checkbox:
        return __________  # B5

def client(factory: ThemeFactory) -> str:
    return __________  # B6

if __name__ == "__main__":
    print(client(DarkTheme()))
    print(client(LightTheme()))
```

Output mong đợi

```text
Dark button | Dark checkbox
Light button | Light checkbox
```

## 08. Abstract Factory · Thực đơn chay và thường

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.

File: 03_abstract_factory/02.py

```python
from abc import ABC, abstractmethod

class MainDish(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Drink(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class VegDish(MainDish):
    def render(self) -> str:
        return "Vegetable rice"

class VegDrink(Drink):
    def render(self) -> str:
        return "Soy milk"

class RegularDish(MainDish):
    def render(self) -> str:
        return "Chicken rice"

class RegularDrink(Drink):
    def render(self) -> str:
        return "Lemon tea"

class MealFactory(ABC):
    @abstractmethod
    def first(self) -> MainDish:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Drink:
        raise NotImplementedError

class VegMeal(__________):  # B1
    def first(self) -> MainDish:
        return __________  # B2

    def second(self) -> Drink:
        return __________  # B3

class RegularMeal(MealFactory):
    def first(self) -> MainDish:
        return __________  # B4

    def second(self) -> Drink:
        return __________  # B5

def client(factory: MealFactory) -> str:
    return __________  # B6

if __name__ == "__main__":
    print(client(VegMeal()))
    print(client(RegularMeal()))
```

Output mong đợi

```text
Vegetable rice | Soy milk
Chicken rice | Lemon tea
```

## 09. Abstract Factory · Bộ đầu trang và chân trang

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.

File: 03_abstract_factory/03.py

```python
from abc import ABC, abstractmethod

class Header(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Footer(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainHeader(Header):
    def render(self) -> str:
        return "Plain header"

class PlainFooter(Footer):
    def render(self) -> str:
        return "Plain footer"

class FancyHeader(Header):
    def render(self) -> str:
        return "Fancy header"

class FancyFooter(Footer):
    def render(self) -> str:
        return "Fancy footer"

class ReportFactory(ABC):
    @abstractmethod
    def first(self) -> Header:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Footer:
        raise NotImplementedError

class PlainReport(__________):  # B1
    def first(self) -> Header:
        return __________  # B2

    def second(self) -> Footer:
        return __________  # B3

class FancyReport(ReportFactory):
    def first(self) -> Header:
        return __________  # B4

    def second(self) -> Footer:
        return __________  # B5

def client(factory: ReportFactory) -> str:
    return __________  # B6

if __name__ == "__main__":
    print(client(PlainReport()))
    print(client(FancyReport()))
```

Output mong đợi

```text
Plain header | Plain footer
Fancy header | Fancy footer
```

## 10. Builder · Lắp bữa ăn

Dựng sản phẩm theo bước. Sau build, builder rỗng nhưng sản phẩm đã trả vẫn giữ dữ liệu.

File: 04_builder/01.py

```python
from abc import ABC, abstractmethod

class Builder(ABC):
    @abstractmethod
    def first(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def build(self) -> list[str]:
        raise NotImplementedError

class MealBuilder(__________):  # B1
    def __init__(self) -> None:
        self.parts: list[str] = []

    def first(self) -> None:
        __________  # B2

    def second(self) -> None:
        __________  # B3

    def build(self) -> list[str]:
        result = __________  # B4
        self.parts.clear()
        return result

class Director:
    def construct(self, builder: Builder) -> list[str]:
        __________  # B5
        builder.second()
        return __________  # B6

if __name__ == "__main__":
    builder = MealBuilder()
    product = Director().construct(builder)
    print(product)
    print(builder.parts)
```

Output mong đợi

```text
['Rice', 'Tea']
[]
```

## 11. Builder · Dựng báo cáo

Dựng sản phẩm theo bước. Sau build, builder rỗng nhưng sản phẩm đã trả vẫn giữ dữ liệu.

File: 04_builder/02.py

```python
from abc import ABC, abstractmethod

class Builder(ABC):
    @abstractmethod
    def first(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def build(self) -> list[str]:
        raise NotImplementedError

class ReportBuilder(__________):  # B1
    def __init__(self) -> None:
        self.parts: list[str] = []

    def first(self) -> None:
        __________  # B2

    def second(self) -> None:
        __________  # B3

    def build(self) -> list[str]:
        result = __________  # B4
        self.parts.clear()
        return result

class Director:
    def construct(self, builder: Builder) -> list[str]:
        __________  # B5
        builder.second()
        return __________  # B6

if __name__ == "__main__":
    builder = ReportBuilder()
    product = Director().construct(builder)
    print(product)
    print(builder.parts)
```

Output mong đợi

```text
['Title', 'Body']
[]
```

## 12. Builder · Lắp máy tính

Dựng sản phẩm theo bước. Sau build, builder rỗng nhưng sản phẩm đã trả vẫn giữ dữ liệu.

File: 04_builder/03.py

```python
from abc import ABC, abstractmethod

class Builder(ABC):
    @abstractmethod
    def first(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def build(self) -> list[str]:
        raise NotImplementedError

class ComputerBuilder(__________):  # B1
    def __init__(self) -> None:
        self.parts: list[str] = []

    def first(self) -> None:
        __________  # B2

    def second(self) -> None:
        __________  # B3

    def build(self) -> list[str]:
        result = __________  # B4
        self.parts.clear()
        return result

class Director:
    def construct(self, builder: Builder) -> list[str]:
        __________  # B5
        builder.second()
        return __________  # B6

if __name__ == "__main__":
    builder = ComputerBuilder()
    product = Director().construct(builder)
    print(product)
    print(builder.parts)
```

Output mong đợi

```text
['CPU i5', 'RAM 16GB']
[]
```

## 13. Adapter · Máy in cũ

Client chỉ dùng Printer; Adapter chuyển lời gọi sang OldPrinter.

File: 05_adapter/01.py

```python
from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_document(self, text: str) -> str:
        raise NotImplementedError

class OldPrinter:
    def old_print(self, text: str) -> str:
        return "LEGACY: " + text

class PrinterAdapter(__________):  # B1
    def __init__(self, legacy: OldPrinter) -> None:
        __________  # B2

    def print_document(self, text: str) -> str:
        return __________  # B3

def client(printer: Printer) -> str:
    return __________  # B4

if __name__ == "__main__":
    print(client(PrinterAdapter(OldPrinter())))
```

Output mong đợi

```text
LEGACY: hello
```

## 14. Adapter · Fahrenheit sang Celsius

Thiết bị cũ trả Fahrenheit, hợp đồng mới yêu cầu Celsius.

File: 05_adapter/02.py

```python
from abc import ABC, abstractmethod

class CelsiusSensor(ABC):
    @abstractmethod
    def read(self) -> float:
        raise NotImplementedError

class FahrenheitSensor:
    def read_fahrenheit(self) -> float:
        return 77.0

class SensorAdapter(__________):  # B1
    def __init__(self, sensor: FahrenheitSensor) -> None:
        __________  # B2

    def read(self) -> float:
        value = __________  # B3
        return __________  # B4

if __name__ == "__main__":
    sensor: CelsiusSensor = SensorAdapter(FahrenheitSensor())
    print(sensor.read())
```

Output mong đợi

```text
25.0
```

## 15. Adapter · Dictionary sang chuỗi

Bộ cũ trả dictionary, client cần chuỗi tên báo cáo.

File: 05_adapter/03.py

```python
from abc import ABC, abstractmethod

class ReportView(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class LegacyReport:
    def dump(self) -> dict[str, str]:
        return {"title": "Weekly report"}

class ReportAdapter(__________):  # B1
    def __init__(self, legacy: LegacyReport) -> None:
        __________  # B2

    def render(self) -> str:
        data = __________  # B3
        return __________  # B4

if __name__ == "__main__":
    report: ReportView = ReportAdapter(LegacyReport())
    print(report.render())
```

Output mong đợi

```text
Weekly report
```

## 16. Decorator · Cà phê thêm sữa và đường

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.

File: 06_decorator/01.py

```python
from abc import ABC, abstractmethod

class Drink(ABC):
    @abstractmethod
    def cost(self) -> int:
        raise NotImplementedError

class Coffee(Drink):
    def cost(self) -> int:
        return 10

class DrinkDecorator(__________):  # B1
    def __init__(self, inner: Drink) -> None:
        __________  # B2

    def cost(self) -> int:
        return __________  # B3

class Milk(DrinkDecorator):
    def cost(self) -> int:
        return __________  # B4

class Sugar(DrinkDecorator):
    def cost(self) -> int:
        return __________  # B5

if __name__ == "__main__":
    item: Drink = __________  # B6
    print(item.cost())
```

Output mong đợi

```text
17
```

## 17. Decorator · Chữ hoa và dấu ngoặc

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.

File: 06_decorator/02.py

```python
from abc import ABC, abstractmethod

class Text(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainText(Text):
    def render(self) -> str:
        return "hello"

class TextDecorator(__________):  # B1
    def __init__(self, inner: Text) -> None:
        __________  # B2

    def render(self) -> str:
        return __________  # B3

class Uppercase(TextDecorator):
    def render(self) -> str:
        return __________  # B4

class Brackets(TextDecorator):
    def render(self) -> str:
        return __________  # B5

if __name__ == "__main__":
    item: Text = __________  # B6
    print(item.render())
```

Output mong đợi

```text
[HELLO]
```

## 18. Decorator · Thêm nhãn và chân trang

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.

File: 06_decorator/03.py

```python
from abc import ABC, abstractmethod

class Message(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainMessage(Message):
    def render(self) -> str:
        return "ready"

class MessageDecorator(__________):  # B1
    def __init__(self, inner: Message) -> None:
        __________  # B2

    def render(self) -> str:
        return __________  # B3

class Label(MessageDecorator):
    def render(self) -> str:
        return __________  # B4

class Footer(MessageDecorator):
    def render(self) -> str:
        return __________  # B5

if __name__ == "__main__":
    item: Message = __________  # B6
    print(item.render())
```

Output mong đợi

```text
INFO: ready | done
```

## 19. Facade · Bật rạp phim

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.

File: 07_facade/01.py

```python
class Projector:
    def on(self) -> str:
        return "Projector on"

class Audio:
    def prepare(self) -> str:
        return "Volume ready"

class Player:
    def play(self) -> str:
        return "Movie playing"

class HomeTheater:
    def __init__(self) -> None:
        self.first = __________  # B1
        self.second = __________  # B2
        self.third = __________  # B3

    def watch(self) -> str:
        steps = [
            __________,  # B4
            self.second.prepare(),
            __________,  # B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = HomeTheater()
    print(__________)  # B6
```

Output mong đợi

```text
Projector on -> Volume ready -> Movie playing
```

## 20. Facade · Đặt đơn hàng giả lập

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.

File: 07_facade/02.py

```python
class Stock:
    def check(self) -> str:
        return "Stock checked"

class Payment:
    def charge(self) -> str:
        return "Payment recorded"

class Shipping:
    def ship(self) -> str:
        return "Parcel created"

class CheckoutFacade:
    def __init__(self) -> None:
        self.first = __________  # B1
        self.second = __________  # B2
        self.third = __________  # B3

    def checkout(self) -> str:
        steps = [
            __________,  # B4
            self.second.charge(),
            __________,  # B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = CheckoutFacade()
    print(__________)  # B6
```

Output mong đợi

```text
Stock checked -> Payment recorded -> Parcel created
```

## 21. Facade · Xuất tài liệu giả lập

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.

File: 07_facade/03.py

```python
class Loader:
    def load(self) -> str:
        return "Loaded"

class Renderer:
    def render(self) -> str:
        return "Rendered"

class Saver:
    def save(self) -> str:
        return "Saved"

class ExportFacade:
    def __init__(self) -> None:
        self.first = __________  # B1
        self.second = __________  # B2
        self.third = __________  # B3

    def export(self) -> str:
        steps = [
            __________,  # B4
            self.second.render(),
            __________,  # B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = ExportFacade()
    print(__________)  # B6
```

Output mong đợi

```text
Loaded -> Rendered -> Saved
```

## 22. Observer · Kênh tin

Hoàn thiện đăng ký, hủy và thông báo. Observer B không nhận lần cuối.

File: 08_observer/01.py

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, value: str) -> None:
        raise NotImplementedError

class Subscriber(__________):  # B1
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, value: str) -> None:
        print(f"{self.name}: {value}")

class NewsAgency:
    def __init__(self) -> None:
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self.observers:
            __________  # B2

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self.observers:
            __________  # B3

    def publish(self, value: str) -> None:
        for observer in __________:  # B4
            __________  # B5

if __name__ == "__main__":
    subject = NewsAgency()
    first = Subscriber("A")
    second = Subscriber("B")
    subject.subscribe(first)
    subject.subscribe(second)
    subject.publish("Release")
    subject.unsubscribe(second)
    subject.publish("Patch")
```

Output mong đợi

```text
A: Release
B: Release
A: Patch
```

## 23. Observer · Trạm thời tiết

Hoàn thiện đăng ký, hủy và thông báo. Observer B không nhận lần cuối.

File: 08_observer/02.py

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, value: str) -> None:
        raise NotImplementedError

class Display(__________):  # B1
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, value: str) -> None:
        print(f"{self.name}: {value}")

class WeatherStation:
    def __init__(self) -> None:
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self.observers:
            __________  # B2

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self.observers:
            __________  # B3

    def publish(self, value: str) -> None:
        for observer in __________:  # B4
            __________  # B5

if __name__ == "__main__":
    subject = WeatherStation()
    first = Display("A")
    second = Display("B")
    subject.subscribe(first)
    subject.subscribe(second)
    subject.publish("30C")
    subject.unsubscribe(second)
    subject.publish("28C")
```

Output mong đợi

```text
A: 30C
B: 30C
A: 28C
```

## 24. Observer · Theo dõi giá

Hoàn thiện đăng ký, hủy và thông báo. Observer B không nhận lần cuối.

File: 08_observer/03.py

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, value: str) -> None:
        raise NotImplementedError

class PriceWatcher(__________):  # B1
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, value: str) -> None:
        print(f"{self.name}: {value}")

class ProductPrice:
    def __init__(self) -> None:
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self.observers:
            __________  # B2

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self.observers:
            __________  # B3

    def publish(self, value: str) -> None:
        for observer in __________:  # B4
            __________  # B5

if __name__ == "__main__":
    subject = ProductPrice()
    first = PriceWatcher("A")
    second = PriceWatcher("B")
    subject.subscribe(first)
    subject.subscribe(second)
    subject.publish("100")
    subject.unsubscribe(second)
    subject.publish("90")
```

Output mong đợi

```text
A: 100
B: 100
A: 90
```

## 25. State · Tài liệu nháp và công bố

Cùng sự kiện advance nhưng hành vi tùy trạng thái; Context không dùng if theo nhãn.

File: 09_state/01.py

```python
from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Document") -> None:
        raise NotImplementedError

class Draft(State):
    label = "Draft"

    def advance(self, context: "Document") -> None:
        __________  # B1

class Published(__________):  # B2
    label = "Published"

    def advance(self, context: "Document") -> None:
        __________  # B3

class Document:
    def __init__(self) -> None:
        self.state: State = __________  # B4

    def advance(self) -> None:
        __________  # B5

    @property
    def status(self) -> str:
        return __________  # B6

if __name__ == "__main__":
    context = Document()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
```

Output mong đợi

```text
Draft
Published
Draft
```

## 26. State · Cửa khóa và mở

Cùng sự kiện advance nhưng hành vi tùy trạng thái; Context không dùng if theo nhãn.

File: 09_state/02.py

```python
from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Door") -> None:
        raise NotImplementedError

class Locked(State):
    label = "Locked"

    def advance(self, context: "Door") -> None:
        __________  # B1

class Unlocked(__________):  # B2
    label = "Unlocked"

    def advance(self, context: "Door") -> None:
        __________  # B3

class Door:
    def __init__(self) -> None:
        self.state: State = __________  # B4

    def advance(self) -> None:
        __________  # B5

    @property
    def status(self) -> str:
        return __________  # B6

if __name__ == "__main__":
    context = Door()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
```

Output mong đợi

```text
Locked
Unlocked
Locked
```

## 27. State · Tác vụ chờ và đang chạy

Cùng sự kiện advance nhưng hành vi tùy trạng thái; Context không dùng if theo nhãn.

File: 09_state/03.py

```python
from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Job") -> None:
        raise NotImplementedError

class Idle(State):
    label = "Idle"

    def advance(self, context: "Job") -> None:
        __________  # B1

class Running(__________):  # B2
    label = "Running"

    def advance(self, context: "Job") -> None:
        __________  # B3

class Job:
    def __init__(self) -> None:
        self.state: State = __________  # B4

    def advance(self) -> None:
        __________  # B5

    @property
    def status(self) -> str:
        return __________  # B6

if __name__ == "__main__":
    context = Job()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
```

Output mong đợi

```text
Idle
Running
Idle
```

## 28. Command · Sửa văn bản rồi undo

Đóng gói yêu cầu và khôi phục giá trị trước đó; Invoker không tự sửa Receiver.

File: 10_command/01.py

```python
from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError

class TextBuffer:
    def __init__(self) -> None:
        self.value: str = "hello"

    def set_value(self, value: str) -> None:
        self.value = value

class ReplaceText(__________):  # B1
    def __init__(self, receiver: TextBuffer, value: str) -> None:
        self.receiver = receiver
        self.value = value
        self.before: str | None = None

    def execute(self) -> None:
        __________  # B2
        __________  # B3

    def undo(self) -> None:
        if self.before is not None:
            __________  # B4

class Invoker:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        __________  # B5
        self.history.append(command)

    def undo_last(self) -> None:
        if self.history:
            __________  # B6

if __name__ == "__main__":
    receiver = TextBuffer()
    invoker = Invoker()
    invoker.run(ReplaceText(receiver, "world"))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
```

Output mong đợi

```text
world
hello
```

## 29. Command · Đổi bộ đếm rồi undo

Đóng gói yêu cầu và khôi phục giá trị trước đó; Invoker không tự sửa Receiver.

File: 10_command/02.py

```python
from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError

class Counter:
    def __init__(self) -> None:
        self.value: int = 10

    def set_value(self, value: int) -> None:
        self.value = value

class SetCounter(__________):  # B1
    def __init__(self, receiver: Counter, value: int) -> None:
        self.receiver = receiver
        self.value = value
        self.before: int | None = None

    def execute(self) -> None:
        __________  # B2
        __________  # B3

    def undo(self) -> None:
        if self.before is not None:
            __________  # B4

class Invoker:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        __________  # B5
        self.history.append(command)

    def undo_last(self) -> None:
        if self.history:
            __________  # B6

if __name__ == "__main__":
    receiver = Counter()
    invoker = Invoker()
    invoker.run(SetCounter(receiver, 25))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
```

Output mong đợi

```text
25
10
```

## 30. Command · Bật đèn giả lập rồi undo

Đóng gói yêu cầu và khôi phục giá trị trước đó; Invoker không tự sửa Receiver.

File: 10_command/03.py

```python
from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError

class Light:
    def __init__(self) -> None:
        self.value: bool = False

    def set_value(self, value: bool) -> None:
        self.value = value

class SetLight(__________):  # B1
    def __init__(self, receiver: Light, value: bool) -> None:
        self.receiver = receiver
        self.value = value
        self.before: bool | None = None

    def execute(self) -> None:
        __________  # B2
        __________  # B3

    def undo(self) -> None:
        if self.before is not None:
            __________  # B4

class Invoker:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        __________  # B5
        self.history.append(command)

    def undo_last(self) -> None:
        if self.history:
            __________  # B6

if __name__ == "__main__":
    receiver = Light()
    invoker = Invoker()
    invoker.run(SetLight(receiver, True))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
```

Output mong đợi

```text
True
False
```
