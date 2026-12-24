"""Lắp máy tính

Dựng sản phẩm theo bước. Sau build, builder rỗng nhưng sản phẩm đã trả vẫn giữ dữ liệu.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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

class ComputerBuilder(...):  # TODO B1
    def __init__(self) -> None:
        self.parts: list[str] = []

    def first(self) -> None:
        ...  # TODO B2

    def second(self) -> None:
        ...  # TODO B3

    def build(self) -> list[str]:
        result = ...  # TODO B4
        self.parts.clear()
        return result

class Director:
    def construct(self, builder: Builder) -> list[str]:
        ...  # TODO B5
        builder.second()
        return ...  # TODO B6

if __name__ == "__main__":
    builder = ComputerBuilder()
    product = Director().construct(builder)
    print(product)
    print(builder.parts)
