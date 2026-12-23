import unittest


def counted(fn):
    def wrapped(*args, **kwargs):
        wrapped.calls += 1
        return fn(*args, **kwargs)

    wrapped.calls = 0
    return wrapped


@counted
def add(a, b):
    return a + b


class TestExample(unittest.TestCase):
    def test_behavior(self):
        add.calls = 0
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add.calls, 1)


if __name__ == "__main__":
    unittest.main()
