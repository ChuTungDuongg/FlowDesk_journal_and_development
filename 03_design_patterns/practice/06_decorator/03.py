"""Thêm nhãn và chân trang

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Message(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainMessage(Message):
    def render(self) -> str:
        return "ready"

class MessageDecorator(...):  # TODO B1
    def __init__(self, inner: Message) -> None:
        ...  # TODO B2

    def render(self) -> str:
        return ...  # TODO B3

class Label(MessageDecorator):
    def render(self) -> str:
        return ...  # TODO B4

class Footer(MessageDecorator):
    def render(self) -> str:
        return ...  # TODO B5

if __name__ == "__main__":
    item: Message = ...  # TODO B6
    print(item.render())
