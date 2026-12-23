from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "03_abstract_factory.py"))

class NordicFactory(base["FurnitureFactory"]):
    def create_chair(self):
        return base["Chair"]("Nordic")

    def create_sofa(self):
        return base["Sofa"]("Nordic")

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        self.assertEqual(NordicFactory().create_chair().style, "Nordic")
        self.assertEqual(NordicFactory().create_sofa().style, "Nordic")

if __name__ == "__main__":
    unittest.main()
