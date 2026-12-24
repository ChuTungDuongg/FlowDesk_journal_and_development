from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def apply(self, amount: int) -> str:
        raise NotImplementedError

class Cash(PaymentStrategy):
    def apply(self, amount: int) -> str:
        return f"Cash: {amount}"

class Card(PaymentStrategy):
    def apply(self, amount: int) -> str:
        return f"Card: {amount}"

class Shop:
    def __init__(self, strategy: PaymentStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy) -> None:
        self.strategy = strategy

    def run(self, amount: int) -> str:
        return self.strategy.apply(amount)

if __name__ == "__main__":
    context = Shop(Cash())
    print(context.run(100))
    context.set_strategy(Card())
    print(context.run(100))
