import unittest


def within_limit(hours, limit):
    return hours <= limit


def evaluate(hours, rule):
    return rule(hours)


p4 = lambda hours: within_limit(hours, 4)
p8 = lambda hours: within_limit(hours, 8)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertFalse(evaluate(6, p4))
        self.assertTrue(evaluate(6, p8))


if __name__ == "__main__":
    unittest.main()
