from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "01_strategy.py"))

class ZaloPay(base["PaymentStrategy"]):
    def pay(self, amount):
        return f"ZaloPay: {amount}"

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        self.assertEqual(base["Shop"](ZaloPay()).checkout(200), "ZaloPay: 200")
        self.assertEqual(base["Shop"](base["Card"]()).checkout(100), "Card: 100")

if __name__ == "__main__":
    unittest.main()
