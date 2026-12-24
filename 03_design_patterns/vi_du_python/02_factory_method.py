import unittest
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def drive(self):
        pass

class Car(Vehicle):
    def drive(self):
        return "Car drives"

class Motorbike(Vehicle):
    def drive(self):
        return "Motorbike drives"

class Factory(ABC):
    @abstractmethod
    def create(self):
        pass

    def test_vehicle(self):
        vehicle = self.create()
        return vehicle.drive()

class CarFactory(Factory):
    def create(self):
        return Car()

class MotorbikeFactory(Factory):
    def create(self):
        return Motorbike()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertIsInstance(CarFactory().create(), Car)
        self.assertIsInstance(MotorbikeFactory().create(), Motorbike)
        self.assertEqual(CarFactory().test_vehicle(), "Car drives")
        self.assertEqual(MotorbikeFactory().test_vehicle(), "Motorbike drives")

def demo():
    print(CarFactory().test_vehicle())
    print(MotorbikeFactory().test_vehicle())

if __name__ == "__main__":
    demo()
