from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "09_state.py"))

class MaintenanceState(base["State"]):
    def insert_money(self, machine):
        return "Maintenance"

    def press_button(self, machine):
        return "Maintenance"

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        machine = base["VendingMachine"]()
        machine.state = MaintenanceState()
        self.assertEqual(machine.insert_money(), "Maintenance")
        self.assertEqual(machine.press_button(), "Maintenance")
        self.assertIsInstance(machine.state, MaintenanceState)

if __name__ == "__main__":
    unittest.main()
