from abc import ABC, abstractmethod

class ShippingStrategy(ABC):
    @abstractmethod
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class Standard(ShippingStrategy):
    def apply(self, amount: int) -> int:
        return amount + 20

class Express(ShippingStrategy):
    def apply(self, amount: int) -> int:
        return amount + 50

class ShippingQuote:
    def __init__(self, strategy: ShippingStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy) -> None:
        self.strategy = strategy

    def run(self, amount: int) -> int:
        return self.strategy.apply(amount)

if __name__ == "__main__":
    context = ShippingQuote(Standard())
    print(context.run(100))
    context.set_strategy(Express())
    print(context.run(100))
