# State

## 1. Nhóm và định nghĩa

**Behavioral.** Ủy quyền hành vi cho đối tượng biểu diễn trạng thái hiện tại.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Máy bán nước ủy quyền hành vi cho trạng thái hiện tại. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
def press_button(has_money):
    if not has_money:
        return "Insert money first"
    return "Drink dispensed"
print(press_button(False))
```

[Mã trước chạy được](vi_du_python/09_state_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class State(ABC):
    @abstractmethod
    def insert_money(self, machine):
        pass

    @abstractmethod
    def press_button(self, machine):
        pass

class IdleState(State):
    def insert_money(self, machine):
        machine.state = HasMoneyState()
        return "Money accepted"

    def press_button(self, machine):
        return "Insert money first"

class HasMoneyState(State):
    def insert_money(self, machine):
        return "Money already inserted"

    def press_button(self, machine):
        machine.state = IdleState()
        return "Drink dispensed"

class VendingMachine:
    def __init__(self):
        self.state = IdleState()

    def insert_money(self):
        return self.state.insert_money(self)

    def press_button(self):
        return self.state.press_button(self)

def demo():
    machine = VendingMachine()
    print(machine.press_button())
    print(machine.insert_money())
    print(machine.press_button())
    print(machine.press_button())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/09_state.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/09_state.py`.

## 6. Vai trò class và method

State định nghĩa sự kiện; IdleState và HasMoneyState quyết định phản ứng và chuyển tiếp. VendingMachine giữ state. Ví dụ không mô phỏng tiền thừa hoặc tồn kho.

## 7. Trace thực thi

Bấm khi Idle → nhắc nạp tiền → insert_money đổi state thành HasMoney → bấm nhận nước, đổi về Idle. State tự chuyển theo sự kiện; Strategy thường do client chọn thuật toán.

## 8. Output thực tế

```text
Insert money first
Money accepted
Drink dispensed
Insert money first
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class State {
        <<abstract>>
        +insert_money(machine)
        +press_button(machine)
    }
    class IdleState {
        +insert_money(machine)
        +press_button(machine)
    }
    class HasMoneyState {
        +insert_money(machine)
        +press_button(machine)
    }
    class VendingMachine {
        +state
        +__init__()
        +insert_money()
        +press_button()
    }
    State <|-- IdleState
    State <|-- HasMoneyState
    VendingMachine --> State : state
    IdleState ..> HasMoneyState
    HasMoneyState ..> IdleState
```

[Hình UML đã render](hinh_minh_hoa/09_state_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
State <|-- IdleState
State <|-- HasMoneyState
VendingMachine --> State : state
IdleState ..> HasMoneyState
HasMoneyState ..> IdleState
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm bảo trì: trước thêm nhánh vào từng hàm sự kiện (2 hàm trong mô hình đầy đủ); sau thêm 1 MaintenanceState và điểm chọn state, sửa 0 method ủy quyền của máy. State có đường chuyển mới vẫn có thể phải sửa: OCP có giới hạn. SRP gom hành vi theo trạng thái. Với vài chuyển tiếp đơn giản, bảng trạng thái đủ rõ. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

Thư viện Python transitions mô hình hóa state, trigger và callback. Nó dùng máy trạng thái cấu hình, khác cách viết một class cho mỗi state trong ví dụ GoF ở đây, nhưng giúp đối chiếu cùng bài toán. [Tài liệu chính thức](https://github.com/pytransitions/transitions). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/09_state.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
VendingMachine giữ State
  -> IdleState: chờ tiền
  -> HasMoneyState: cho bán
  -> Nhận nước rồi trở về IdleState
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
