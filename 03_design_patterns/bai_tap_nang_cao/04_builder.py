from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "04_builder.py"))

class VegetarianBuilder(base["BurgerBuilder"]):
    def add(self, ingredient):
        if ingredient in ("beef", "bacon"):
            raise ValueError("Vegetarian burger")
        return super().add(ingredient)

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        builder = VegetarianBuilder()
        self.assertEqual(builder.add("lettuce").build().describe(), "bun, lettuce")
        with self.assertRaises(ValueError):
            builder.add("beef")

if __name__ == "__main__":
    unittest.main()
