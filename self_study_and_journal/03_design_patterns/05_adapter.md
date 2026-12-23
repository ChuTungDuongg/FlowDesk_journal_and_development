# Adapter

## 1. Nhóm và định nghĩa

**Structural.** Chuyển giao diện có sẵn sang giao diện bên dùng mong đợi.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Chuyển giao diện pay(amount) mà Shop cần sang transfer(amount) của MoMo cũ. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
class LegacyMomo:
    def transfer(self, amount):
        return f"Momo transfer: {amount}"
# Client phải biết tên method của nguồn cũ.
print(LegacyMomo().transfer(100))
```

[Mã trước chạy được](vi_du_python/05_adapter_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class LegacyMomo:
    def transfer(self, amount):
        return f"Momo transfer: {amount}"

class MomoAdapter(Payment):
    def __init__(self, momo):
        self.momo = momo

    def pay(self, amount):
        return self.momo.transfer(amount)

class Shop:
    def __init__(self, payment):
        self.payment = payment

    def checkout(self, amount):
        return self.payment.pay(amount)

def demo():
    shop = Shop(MomoAdapter(LegacyMomo()))
    print(shop.checkout(100))

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/05_adapter.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/05_adapter.py`.

## 6. Vai trò class và method

Payment là giao diện đích; LegacyMomo chỉ có transfer, không có pay. MomoAdapter kế thừa Payment, giữ self.momo và dịch lời gọi. Đây là mô phỏng, không gọi API MoMo thật.

## 7. Trace thực thi

Client bọc LegacyMomo bằng MomoAdapter → truyền vào Shop → checkout gọi payment.pay → adapter gọi self.momo.transfer → trả kết quả ngược về client.

## 8. Output thực tế

```text
Momo transfer: 100
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Payment {
        <<abstract>>
        +pay(amount)
    }
    class LegacyMomo {
        +transfer(amount)
    }
    class MomoAdapter {
        +momo
        +__init__(momo)
        +pay(amount)
    }
    class Shop {
        +payment
        +__init__(payment)
        +checkout(amount)
    }
    Payment <|-- MomoAdapter
    MomoAdapter --> LegacyMomo : momo
    Shop --> Payment : pay
```

[Hình UML đã render](hinh_minh_hoa/05_adapter_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
Payment <|-- MomoAdapter
MomoAdapter --> LegacyMomo : momo
Shop --> Payment : pay
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm nguồn có send: trước N client gọi trực tiếp phải sửa N nơi; sau thêm 1 adapter và đổi wiring, sửa 0 method Shop. DIP tách client khỏi nguồn; SRP tập trung việc chuyển đổi. Không cần adapter nếu có thể thống nhất giao diện trực tiếp một cách đơn giản. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

io.TextIOWrapper bọc luồng nhị phân và cung cấp giao diện văn bản, tương tự chuyển giao diện tại biên. [Tài liệu chính thức](https://docs.python.org/3/library/io.html#io.TextIOWrapper). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/05_adapter.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
Shop cần Payment.pay
  -> MomoAdapter dịch pay thành transfer
  -> LegacyMomo giữ nguyên
  -> Adapter đổi giao diện, Facade gom quy trình
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
