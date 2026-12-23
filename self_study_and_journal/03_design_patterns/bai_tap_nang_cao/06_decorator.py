import unittest

from functools import wraps


def counted(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        wrapped.calls += 1
        return fn(*args, **kwargs)

    wrapped.calls = 0
    return wrapped


@counted
def fail():
    raise ValueError("failed")


class TestAdvanced(unittest.TestCase):
    def test_metadata_and_error(self):
        fail.calls = 0
        self.assertEqual(fail.__name__, "fail")
        with self.assertRaises(ValueError):
            fail()
        self.assertEqual(fail.calls, 1)


if __name__ == "__main__":
    unittest.main()
