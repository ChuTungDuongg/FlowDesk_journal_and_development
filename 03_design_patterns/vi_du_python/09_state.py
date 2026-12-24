import unittest
from abc import ABC, abstractmethod

class State(ABC):
    @abstractmethod
    def insert_money(self, machine):
        pass

    @abstractmethod
    def press_button(self, machine):
        pass

class IdleState(State):
    def insert_money(self, machine):
        machine.state = HasMoneyState()
        return "Money accepted"

    def press_button(self, machine):
        return "Insert money first"

class HasMoneyState(State):
    def insert_money(self, machine):
        return "Money already inserted"

    def press_button(self, machine):
        machine.state = IdleState()
        return "Drink dispensed"

class VendingMachine:
    def __init__(self):
        self.state = IdleState()

    def insert_money(self):
        return self.state.insert_money(self)

    def press_button(self):
        return self.state.press_button(self)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        machine = VendingMachine()
        self.assertEqual(machine.press_button(), "Insert money first")
        self.assertEqual(machine.insert_money(), "Money accepted")
        self.assertIsInstance(machine.state, HasMoneyState)
        self.assertEqual(machine.insert_money(), "Money already inserted")
        self.assertEqual(machine.press_button(), "Drink dispensed")
        self.assertIsInstance(machine.state, IdleState)

def demo():
    machine = VendingMachine()
    print(machine.press_button())
    print(machine.insert_money())
    print(machine.press_button())
    print(machine.press_button())

if __name__ == "__main__":
    demo()
