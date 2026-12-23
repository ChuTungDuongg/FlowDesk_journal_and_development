import unittest


class ReportBuilder:
    def __init__(self):
        self.period = None
        self.limit = None

    def for_period(self, period):
        self.period = period
        return self

    def with_limit(self, limit):
        self.limit = limit
        return self

    def build(self):
        if not self.period or self.limit is None:
            raise ValueError("missing fields")
        return (self.period, self.limit)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            ReportBuilder().for_period("week").with_limit(4).build(),
            ("week", 4),
        )
        with self.assertRaises(ValueError):
            ReportBuilder().build()


if __name__ == "__main__":
    unittest.main()
