import unittest
from abc import ABC, abstractmethod

class Burger:
    def __init__(self, ingredients):
        self.ingredients = list(ingredients)

    def describe(self):
        return ", ".join(self.ingredients)

class BurgerBuilder:
    def __init__(self):
        self.ingredients = ["bun"]

    def add(self, ingredient):
        if not ingredient:
            raise ValueError("Ingredient required")
        self.ingredients.append(ingredient)
        return self

    def build(self):
        return Burger(self.ingredients)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        builder = BurgerBuilder()
        first = builder.add("beef").build()
        builder.add("cheese")
        self.assertEqual(first.describe(), "bun, beef")
        self.assertEqual(builder.build().describe(), "bun, beef, cheese")
        with self.assertRaises(ValueError):
            builder.add("")

def demo():
    builder = BurgerBuilder()
    builder.add("beef")
    builder.add("cheese")
    print(builder.build().describe())

if __name__ == "__main__":
    demo()
