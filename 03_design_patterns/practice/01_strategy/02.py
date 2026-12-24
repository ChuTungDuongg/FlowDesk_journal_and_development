"""Giảm giá

Điền interface và thuật toán; Context đổi cách xử lý mà không thêm if theo từng loại.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Discount(...):  # TODO B1
    ...  # TODO B2
    def apply(self, amount: int) -> int:
        raise NotImplementedError

class TenPercent(Discount):
    def apply(self, amount: int) -> int:
        ...  # TODO B3

class TwentyOff(Discount):
    def apply(self, amount: int) -> int:
        ...  # TODO B4

class Checkout:
    def __init__(self, strategy: Discount) -> None:
        self.strategy = strategy

    def set_strategy(self, strategy: Discount) -> None:
        ...  # TODO B5

    def run(self, amount: int) -> int:
        ...  # TODO B6

if __name__ == "__main__":
    context = Checkout(TenPercent())
    print(context.run(100))
    context.set_strategy(TwentyOff())
    print(context.run(100))
