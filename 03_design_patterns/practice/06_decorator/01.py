"""Cà phê thêm sữa và đường

Bọc đối tượng qua nhiều lớp, giữ cùng hợp đồng Component và đúng thứ tự gọi.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Drink(ABC):
    @abstractmethod
    def cost(self) -> int:
        raise NotImplementedError

class Coffee(Drink):
    def cost(self) -> int:
        return 10

class DrinkDecorator(...):  # TODO B1
    def __init__(self, inner: Drink) -> None:
        ...  # TODO B2

    def cost(self) -> int:
        return ...  # TODO B3

class Milk(DrinkDecorator):
    def cost(self) -> int:
        return ...  # TODO B4

class Sugar(DrinkDecorator):
    def cost(self) -> int:
        return ...  # TODO B5

if __name__ == "__main__":
    item: Drink = ...  # TODO B6
    print(item.cost())
