# Builder

## 1. Nhóm và định nghĩa

**Creational.** Tách quá trình tạo đối tượng phức tạp thành các bước cấu hình.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Dựng hamburger từng bước với thành phần tùy chọn. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def burger(meat, cheese, lettuce):
    return ["bun", meat, cheese, lettuce]
print(burger("beef", None, "lettuce"))
```

[Mã trước chạy được](vi_du_python/04_builder_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Burger:
    def __init__(self, ingredients):
        self.ingredients = list(ingredients)

    def describe(self):
        return ", ".join(self.ingredients)

class BurgerBuilder:
    def __init__(self):
        self.ingredients = ["bun"]

    def add(self, ingredient):
        if not ingredient:
            raise ValueError("Ingredient required")
        self.ingredients.append(ingredient)
        return self

    def build(self):
        return Burger(self.ingredients)

def demo():
    builder = BurgerBuilder()
    builder.add("beef")
    builder.add("cheese")
    print(builder.build().describe())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/04_builder.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/04_builder.py`.

## 6. Vai trò class và method

Burger là kết quả. BurgerBuilder giữ cấu hình, add trả self cho phép nối lời gọi; build tạo Burger sao chép danh sách nên sửa builder không làm đổi burger đã tạo.

## 7. Trace thực thi

Client tạo builder có bun → add beef → add cheese → build tạo Burger → describe nối thành chuỗi.

## 8. Output thực tế

```text
bun, beef, cheese
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Burger {
        +ingredients
        +__init__(ingredients)
        +describe()
    }
    class BurgerBuilder {
        +ingredients
        +__init__()
        +add(ingredient)
        +build()
    }
    BurgerBuilder ..> Burger : builds
```

[Hình UML đã render](hinh_minh_hoa/04_builder_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
BurgerBuilder ..> Burger : builds
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm bacon: trước thêm tham số ở hàm và đổi các lời gọi theo vị trí; sau gọi add("bacon"), sửa 0 method builder. SRP tách quá trình dựng khỏi kết quả. Với ít tham số độc lập, constructor có keyword arguments đơn giản hơn. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

SQLAlchemy Select xây truy vấn qua where và order_by; thường trả biểu thức mới, khác builder mutable trong ví dụ. [Tài liệu chính thức](https://docs.sqlalchemy.org/en/20/tutorial/data_select.html). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. Riêng Builder: tạo burger chay, từ chối beef và bacon. So sánh [lời giải và unit test](bai_tap_nang_cao/04_builder.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
BurgerBuilder giữ cấu hình tạm
  -> add từng thành phần; build tạo Burger
  -> Copy danh sách để giữ kết quả cũ
  -> Ít tùy chọn: cân nhắc constructor
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
