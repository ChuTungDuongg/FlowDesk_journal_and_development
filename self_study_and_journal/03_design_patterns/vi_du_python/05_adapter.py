import unittest


class LegacyClock:
    def minutes(self):
        return 90


class SecondsAdapter:
    def __init__(self, legacy):
        self.legacy = legacy

    def elapsed_seconds(self):
        return self.legacy.minutes() * 60


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            SecondsAdapter(LegacyClock()).elapsed_seconds(), 5400
        )


if __name__ == "__main__":
    unittest.main()
