# Abstract Factory

## 1. Nhóm và định nghĩa

**Creational.** Tạo một họ sản phẩm liên quan mà client không phụ thuộc lớp cụ thể.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Tạo ghế và sofa cùng họ hiện đại hoặc cổ điển. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def room(style):
    if style == "modern":
        return "Modern chair", "Modern sofa"
    return "Classic chair", "Classic sofa"
print(room("modern"))
```

[Mã trước chạy được](vi_du_python/03_abstract_factory_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Chair:
    def __init__(self, style):
        self.style = style

    def sit(self):
        return f"{self.style} chair"

class Sofa:
    def __init__(self, style):
        self.style = style

    def relax(self):
        return f"{self.style} sofa"

class FurnitureFactory(ABC):
    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_sofa(self):
        pass

class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return Chair("Modern")

    def create_sofa(self):
        return Sofa("Modern")

class ClassicFactory(FurnitureFactory):
    def create_chair(self):
        return Chair("Classic")

    def create_sofa(self):
        return Sofa("Classic")

def demo():
    factory = ModernFactory()
    print(factory.create_chair().sit())
    print(factory.create_sofa().relax())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/03_abstract_factory.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/03_abstract_factory.py`.

## 6. Vai trò class và method

FurnitureFactory khai báo hai method tạo. ModernFactory và ClassicFactory chọn họ. Chair và Sofa là sản phẩm giữ style; không cần thêm tên class sản phẩm để minh họa hai họ.

## 7. Trace thực thi

Client chọn ModernFactory → create_chair tạo Chair("Modern") → sit trả nhãn → create_sofa tạo Sofa("Modern") → relax trả nhãn cùng họ.

## 8. Output thực tế

```text
Modern chair
Modern sofa
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Chair {
        +style
        +__init__(style)
        +sit()
    }
    class Sofa {
        +style
        +__init__(style)
        +relax()
    }
    class FurnitureFactory {
        <<abstract>>
        +create_chair()
        +create_sofa()
    }
    class ModernFactory {
        +create_chair()
        +create_sofa()
    }
    class ClassicFactory {
        +create_chair()
        +create_sofa()
    }
    FurnitureFactory <|-- ModernFactory
    FurnitureFactory <|-- ClassicFactory
    FurnitureFactory ..> Chair : creates
    FurnitureFactory ..> Sofa : creates
```

[Hình UML đã render](hinh_minh_hoa/03_abstract_factory_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
FurnitureFactory <|-- ModernFactory
FurnitureFactory <|-- ClassicFactory
FurnitureFactory ..> Chair : creates
FurnitureFactory ..> Sofa : creates
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm họ Nordic: trước sửa 1 hàm room; sau thêm 1 NordicFactory và đổi wiring, sửa 0 method client tạo ghế/sofa. OCP áp dụng theo chiều thêm họ; thêm sản phẩm Table lại phải sửa hợp đồng và mọi factory. Dùng khi các sản phẩm cần tương thích; một sản phẩm đơn lẻ không cần họ factory. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

DbProviderFactory tạo cả connection và command thuộc provider tương ứng, tương tự một họ sản phẩm. [Tài liệu chính thức](https://learn.microsoft.com/en-us/dotnet/api/system.data.common.dbproviderfactory). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/03_abstract_factory.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
FurnitureFactory tạo cả Chair và Sofa
  -> ModernFactory hoặc ClassicFactory chọn họ
  -> Thêm họ dễ; thêm loại sản phẩm tốn sửa nhiều factory
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
