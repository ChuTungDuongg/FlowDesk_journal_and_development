import unittest


class Builder:
    def __init__(self):
        self.period, self.limit = None, None

    def for_period(self, period):
        self.period = period
        return self

    def with_limit(self, limit):
        self.limit = limit
        return self

    def build(self):
        if not self.period or self.limit is None or self.limit < 0:
            raise ValueError("invalid report")
        return self.period, self.limit


class TestAdvanced(unittest.TestCase):
    def test_validation(self):
        self.assertEqual(
            Builder().for_period("week").with_limit(0).build(),
            ("week", 0),
        )
        for builder in (
            Builder(),
            Builder().for_period("week"),
            Builder().for_period("week").with_limit(-1),
        ):
            with self.assertRaises(ValueError):
                builder.build()


if __name__ == "__main__":
    unittest.main()
