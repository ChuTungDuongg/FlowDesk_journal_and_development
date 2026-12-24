"""Sửa văn bản rồi undo

Đóng gói yêu cầu và khôi phục giá trị trước đó; Invoker không tự sửa Receiver.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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

class ReplaceText(...):  # TODO B1
    def __init__(self, receiver: TextBuffer, value: str) -> None:
        self.receiver = receiver
        self.value = value
        self.before: str | None = None

    def execute(self) -> None:
        ...  # TODO B2
        ...  # TODO B3

    def undo(self) -> None:
        if self.before is not None:
            ...  # TODO B4

class Invoker:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        ...  # TODO B5
        self.history.append(command)

    def undo_last(self) -> None:
        if self.history:
            ...  # TODO B6

if __name__ == "__main__":
    receiver = TextBuffer()
    invoker = Invoker()
    invoker.run(ReplaceText(receiver, "world"))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
