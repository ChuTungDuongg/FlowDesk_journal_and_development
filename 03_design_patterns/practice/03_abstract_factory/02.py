"""Thực đơn chay và thường

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class MainDish(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Drink(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class VegDish(MainDish):
    def render(self) -> str:
        return "Vegetable rice"

class VegDrink(Drink):
    def render(self) -> str:
        return "Soy milk"

class RegularDish(MainDish):
    def render(self) -> str:
        return "Chicken rice"

class RegularDrink(Drink):
    def render(self) -> str:
        return "Lemon tea"

class MealFactory(ABC):
    @abstractmethod
    def first(self) -> MainDish:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Drink:
        raise NotImplementedError

class VegMeal(...):  # TODO B1
    def first(self) -> MainDish:
        return ...  # TODO B2

    def second(self) -> Drink:
        return ...  # TODO B3

class RegularMeal(MealFactory):
    def first(self) -> MainDish:
        return ...  # TODO B4

    def second(self) -> Drink:
        return ...  # TODO B5

def client(factory: MealFactory) -> str:
    return ...  # TODO B6

if __name__ == "__main__":
    print(client(VegMeal()))
    print(client(RegularMeal()))
