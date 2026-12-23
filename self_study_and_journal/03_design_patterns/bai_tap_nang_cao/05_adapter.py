import unittest


class Adapter:
    def __init__(self, legacy):
        self.legacy = legacy

    def elapsed_seconds(self):
        minutes = self.legacy.minutes()
        if not isinstance(minutes, int) or minutes < 0:
            raise ValueError("invalid minutes")
        return minutes * 60


class Fake:
    def __init__(self, value):
        self.value = value

    def minutes(self):
        return self.value


class TestAdvanced(unittest.TestCase):
    def test_adapter(self):
        self.assertEqual(Adapter(Fake(90)).elapsed_seconds(), 5400)
        with self.assertRaises(ValueError):
            Adapter(Fake(-1)).elapsed_seconds()


if __name__ == "__main__":
    unittest.main()
