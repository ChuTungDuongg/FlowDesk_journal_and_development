from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "02_factory_method.py"))

class Bus(base["Vehicle"]):
    def drive(self):
        return "Bus drives"

class BusFactory(base["Factory"]):
    def create(self):
        return Bus()

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        self.assertIsInstance(BusFactory().create(), Bus)
        self.assertEqual(BusFactory().test_vehicle(), "Bus drives")
        self.assertEqual(base["CarFactory"]().test_vehicle(), "Car drives")

if __name__ == "__main__":
    unittest.main()
