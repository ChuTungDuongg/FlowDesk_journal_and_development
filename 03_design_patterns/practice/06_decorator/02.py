"""Chữ hoa và dấu ngoặc

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Text(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainText(Text):
    def render(self) -> str:
        return "hello"

class TextDecorator(...):  # TODO B1
    def __init__(self, inner: Text) -> None:
        ...  # TODO B2

    def render(self) -> str:
        return ...  # TODO B3

class Uppercase(TextDecorator):
    def render(self) -> str:
        return ...  # TODO B4

class Brackets(TextDecorator):
    def render(self) -> str:
        return ...  # TODO B5

if __name__ == "__main__":
    item: Text = ...  # TODO B6
    print(item.render())
