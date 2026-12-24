"""Phí giao hàng

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class ShippingStrategy(...):  # TODO B1
    ...  # TODO B2
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class Standard(ShippingStrategy):
    def apply(self, amount: int) -> int:
        ...  # TODO B3

class Express(ShippingStrategy):
    def apply(self, amount: int) -> int:
        ...  # TODO B4

class ShippingQuote:
    def __init__(self, strategy: ShippingStrategy) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy) -> None:
        ...  # TODO B5

    def run(self, amount: int) -> int:
        ...  # TODO B6

if __name__ == "__main__":
    context = ShippingQuote(Standard())
    print(context.run(100))
    context.set_strategy(Express())
    print(context.run(100))
