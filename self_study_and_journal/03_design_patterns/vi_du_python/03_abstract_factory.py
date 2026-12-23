import unittest


class LightFactory:
    def button(self):
        return "light button"

    def dialog(self):
        return "light dialog"


class DarkFactory:
    def button(self):
        return "dark button"

    def dialog(self):
        return "dark dialog"


def render(factory):
    return factory.button(), factory.dialog()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            render(DarkFactory()), ("dark button", "dark dialog")
        )
        self.assertEqual(render(LightFactory())[0], "light button")


if __name__ == "__main__":
    unittest.main()
