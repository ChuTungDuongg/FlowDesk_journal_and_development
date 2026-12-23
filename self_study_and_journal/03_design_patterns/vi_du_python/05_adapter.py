import unittest
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class LegacyMomo:
    def transfer(self, amount):
        return f"Momo transfer: {amount}"

class MomoAdapter(Payment):
    def __init__(self, momo):
        self.momo = momo

    def pay(self, amount):
        return self.momo.transfer(amount)

class Shop:
    def __init__(self, payment):
        self.payment = payment

    def checkout(self, amount):
        return self.payment.pay(amount)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertFalse(hasattr(LegacyMomo(), "pay"))
        self.assertEqual(Shop(MomoAdapter(LegacyMomo())).checkout(100), "Momo transfer: 100")

def demo():
    shop = Shop(MomoAdapter(LegacyMomo()))
    print(shop.checkout(100))

if __name__ == "__main__":
    demo()
