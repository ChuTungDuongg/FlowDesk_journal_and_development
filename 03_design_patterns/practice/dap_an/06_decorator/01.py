from abc import ABC, abstractmethod

class Drink(ABC):
    @abstractmethod
    def cost(self) -> int:
        raise NotImplementedError

class Coffee(Drink):
    def cost(self) -> int:
        return 10

class DrinkDecorator(Drink):
    def __init__(self, inner: Drink) -> None:
        self.inner = inner

    def cost(self) -> int:
        return self.inner.cost()

class Milk(DrinkDecorator):
    def cost(self) -> int:
        return super().cost() + 5

class Sugar(DrinkDecorator):
    def cost(self) -> int:
        return super().cost() + 2

if __name__ == "__main__":
    item: Drink = Sugar(Milk(Coffee()))
    print(item.cost())
