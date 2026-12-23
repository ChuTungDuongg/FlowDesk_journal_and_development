import unittest
from abc import ABC, abstractmethod

class Chair:
    def __init__(self, style):
        self.style = style

    def sit(self):
        return f"{self.style} chair"

class Sofa:
    def __init__(self, style):
        self.style = style

    def relax(self):
        return f"{self.style} sofa"

class FurnitureFactory(ABC):
    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_sofa(self):
        pass

class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return Chair("Modern")

    def create_sofa(self):
        return Sofa("Modern")

class ClassicFactory(FurnitureFactory):
    def create_chair(self):
        return Chair("Classic")

    def create_sofa(self):
        return Sofa("Classic")


class TestExample(unittest.TestCase):
    def test_behavior(self):
        for factory in (ModernFactory(), ClassicFactory()):
            self.assertEqual(factory.create_chair().style, factory.create_sofa().style)
        self.assertEqual(ClassicFactory().create_sofa().relax(), "Classic sofa")

def demo():
    factory = ModernFactory()
    print(factory.create_chair().sit())
    print(factory.create_sofa().relax())

if __name__ == "__main__":
    demo()
