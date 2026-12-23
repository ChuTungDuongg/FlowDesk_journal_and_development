import unittest


class ContrastFactory:
    def button(self):
        return "contrast button"

    def dialog(self):
        return "contrast dialog"


def render(factory):
    return factory.button(), factory.dialog()


class TestAdvanced(unittest.TestCase):
    def test_same_family(self):
        self.assertEqual(
            render(ContrastFactory()),
            ("contrast button", "contrast dialog"),
        )


if __name__ == "__main__":
    unittest.main()
