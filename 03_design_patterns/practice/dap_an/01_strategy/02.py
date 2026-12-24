from abc import ABC, abstractmethod

class Discount(ABC):
    @abstractmethod
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class TenPercent(Discount):
    def apply(self, amount: int) -> int:
        return amount * 90 // 100

class TwentyOff(Discount):
    def apply(self, amount: int) -> int:
        return max(0, amount - 20)

class Checkout:
    def __init__(self, strategy: Discount) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: Discount) -> None:
        self.strategy = strategy

    def run(self, amount: int) -> int:
        return self.strategy.apply(amount)

if __name__ == "__main__":
    context = Checkout(TenPercent())
    print(context.run(100))
    context.set_strategy(TwentyOff())
    print(context.run(100))
