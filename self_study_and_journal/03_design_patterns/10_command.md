# Command

## 1. Nhóm và định nghĩa

**Behavioral.** Đóng gói yêu cầu thành đối tượng để tách bên gọi khỏi bên thực hiện.

## 2–4. Ví dụ đời thực, vấn đề và mã trước

Điều khiển đèn thông qua đối tượng lệnh bật hoặc tắt. Mã trước gắn client trực tiếp với lựa chọn hoặc quy trình. Khi có thêm biến thể, nơi chọn hoặc nơi gọi cũng phải đổi.

```python
class Light:
    def turn_on(self):
        return "Light on"
print(Light().turn_on())
```

[Mã trước chạy được](vi_du_python/10_command_before.py).

## 5. Mã sau khi áp dụng

```python
from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

class Light:
    def turn_on(self):
        return "Light on"

    def turn_off(self):
        return "Light off"

class TurnOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.turn_on()

class TurnOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.turn_off()

class RemoteControl:
    def __init__(self, command):
        self.command = command

    def set_command(self, command):
        self.command = command

    def press(self):
        return self.command.execute()

def demo():
    light = Light()
    remote = RemoteControl(TurnOnCommand(light))
    print(remote.press())
    remote.set_command(TurnOffCommand(light))
    print(remote.press())

if __name__ == "__main__":
    demo()

```

[Mã đầy đủ và unit test](vi_du_python/10_command.py). Method trả dữ liệu để dễ kiểm thử; client in kết quả. Từ root repo chạy `python self_study_and_journal/03_design_patterns/vi_du_python/10_command.py`.

## 6. Vai trò class và method

Command.execute là hợp đồng. Light là receiver, RemoteControl là invoker. Hai concrete command gọi thao tác tương ứng của Light.

## 7. Trace thực thi

Client tạo Light → gói trong TurnOnCommand → RemoteControl.press gọi execute → command gọi light.turn_on → trả kết quả ngược. set_command đổi yêu cầu mà không sửa remote.

## 8. Output thực tế

```text
Light on
Light off
```

## 9. UML Class Diagram

```mermaid
classDiagram
    direction LR
    class Command {
        <<abstract>>
        +execute()
    }
    class Light {
        +turn_on()
        +turn_off()
    }
    class TurnOnCommand {
        +light
        +__init__(light)
        +execute()
    }
    class TurnOffCommand {
        +light
        +__init__(light)
        +execute()
    }
    class RemoteControl {
        +command
        +__init__(command)
        +set_command(command)
        +press()
    }
    Command <|-- TurnOnCommand
    Command <|-- TurnOffCommand
    RemoteControl --> Command
    TurnOnCommand --> Light
    TurnOffCommand --> Light
```

[Hình UML đã render](hinh_minh_hoa/10_command_1.png). Tam giác rỗng chỉ kế thừa; mũi tên thường chỉ phụ thuộc hoặc giữ tham chiếu.

## 10. ASCII chép tay

```text
Command <|-- TurnOnCommand
Command <|-- TurnOffCommand
RemoteControl --> Command
TurnOnCommand --> Light
TurnOffCommand --> Light
```

## 11–14. Bảo trì, tính năng mới, SOLID và giới hạn

Thêm lệnh ghép: trước remote phải biết quy trình mới; sau thêm 1 MacroCommand và cấu hình client, sửa 0 method RemoteControl. DIP cho invoker dùng hợp đồng; OCP mở rộng lệnh. Undo và retry cần thiết kế riêng, không tự có. Một nút cố định gọi một hàm thì chưa cần Command. Số thành phần trên chỉ tính mã nghiệp vụ của ví dụ, không tính test và wiring. Giữ test hành vi cũ khi thêm tính năng để kiểm tra hồi quy.

## 15. Framework và tài liệu gốc

.NET ICommand có Execute và CanExecute, thường dùng để nối hành động UI với lệnh trong WPF. [Tài liệu chính thức](https://learn.microsoft.com/en-us/dotnet/api/system.windows.input.icommand). Không cần cài framework để chạy bài học.

## 16. Unit test và bài nâng cao

Test trong file ví dụ kiểm tra hành vi chính. Bài tập: tự triển khai phần mở rộng ở mục 11–14. So sánh [lời giải và unit test](bai_tap_nang_cao/10_command.py). Chạy tất cả bằng `python self_study_and_journal/run_checks.py`. Lời giải dùng runpy để nạp đúng ví dụ cơ sở, không sao chép class.

## 17. Mindmap ôn vấn đáp

```text
RemoteControl là invoker
  -> Command.execute là hợp đồng
  -> TurnOnCommand / TurnOffCommand giữ Light
  -> Light là receiver, thực hiện thao tác
```

Câu hỏi: che mã và vẽ lại UML; giải thích self tại từng bước. Sau khi hiểu ví dụ, mới cân nhắc ranh giới tương tự trong FlowDesk. Đây là liên hệ học tập, không thay đổi kiến trúc dự án.
