import unittest
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(PaymentStrategy):
    def pay(self, amount):
        return f"Cash: {amount}"

class Card(PaymentStrategy):
    def pay(self, amount):
        return f"Card: {amount}"

class Momo(PaymentStrategy):
    def pay(self, amount):
        return f"Momo: {amount}"

class Shop:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        return self.strategy.pay(amount)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        shop = Shop(Cash())
        self.assertEqual(shop.checkout(100), "Cash: 100")
        shop.set_strategy(Momo())
        self.assertEqual(shop.checkout(100), "Momo: 100")
        with self.assertRaises(ValueError):
            shop.checkout(0)

def demo():
    shop = Shop(Cash())
    print(shop.checkout(100))
    shop.set_strategy(Card())
    print(shop.checkout(100))
    shop.set_strategy(Momo())
    print(shop.checkout(100))

if __name__ == "__main__":
    demo()
