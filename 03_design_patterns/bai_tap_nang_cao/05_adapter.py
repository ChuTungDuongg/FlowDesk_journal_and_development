from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "05_adapter.py"))

class LegacyBank:
    def send(self, amount):
        return f"Bank: {amount}"

class BankAdapter(base["Payment"]):
    def __init__(self, bank):
        self.bank = bank

    def pay(self, amount):
        return self.bank.send(amount)

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        self.assertEqual(base["Shop"](BankAdapter(LegacyBank())).checkout(50), "Bank: 50")
        self.assertEqual(base["MomoAdapter"](base["LegacyMomo"]()).pay(10), "Momo transfer: 10")

if __name__ == "__main__":
    unittest.main()
