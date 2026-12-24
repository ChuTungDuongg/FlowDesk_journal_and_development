"""Thanh toán

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class PaymentStrategy(...):  # TODO B1
    ...  # TODO B2
    def apply(self, amount: int) -> str:
        raise NotImplementedError

class Cash(PaymentStrategy):
    def apply(self, amount: int) -> str:
        ...  # TODO B3

class Card(PaymentStrategy):
    def apply(self, amount: int) -> str:
        ...  # TODO B4

class Shop:
    def __init__(self, strategy: PaymentStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy) -> None:
        ...  # TODO B5

    def run(self, amount: int) -> str:
        ...  # TODO B6

if __name__ == "__main__":
    context = Shop(Cash())
    print(context.run(100))
    context.set_strategy(Card())
    print(context.run(100))
