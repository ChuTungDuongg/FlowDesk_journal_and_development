from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "06_decorator.py"))

class CaramelDecorator(base["Coffee"]):
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 7

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        coffee = CaramelDecorator(base["MilkDecorator"](base["BasicCoffee"]()))
        self.assertEqual(coffee.cost(), 32)
        self.assertEqual(base["BasicCoffee"]().cost(), 20)

if __name__ == "__main__":
    unittest.main()
