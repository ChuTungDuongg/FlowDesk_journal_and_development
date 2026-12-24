import unittest
from abc import ABC, abstractmethod

class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass

class BasicCoffee(Coffee):
    def cost(self):
        return 20

class MilkDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 5

class SugarDecorator(Coffee):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 2


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(BasicCoffee().cost(), 20)
        self.assertEqual(MilkDecorator(BasicCoffee()).cost(), 25)
        self.assertEqual(SugarDecorator(MilkDecorator(BasicCoffee())).cost(), 27)

def demo():
    coffee = SugarDecorator(MilkDecorator(BasicCoffee()))
    print(coffee.cost())

if __name__ == "__main__":
    demo()
