from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(Payment):
    def pay(self, amount):
        return f"Cash: {amount}"

class Card(Payment):
    def pay(self, amount):
        return f"Card: {amount}"

class Momo(Payment):
    def pay(self, amount):
        return f"Momo: {amount}"

class ZaloPay(Payment):
    def pay(self, amount):
        return f"ZaloPay: {amount}"

class Shop:
    def __init__(self, payment):
        self.payment = payment

    def checkout(self, amount):
        return self.payment.pay(amount)

if __name__ == "__main__":
    print(Shop(ZaloPay()).checkout(100))
