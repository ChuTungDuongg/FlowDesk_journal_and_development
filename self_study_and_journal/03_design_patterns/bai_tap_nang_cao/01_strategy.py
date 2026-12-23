import unittest


def make_rule(limit):
    if limit < 0:
        raise ValueError("invalid limit")

    def rule(seconds):
        if seconds < 0:
            raise ValueError("invalid duration")
        return seconds <= limit

    return rule


class TestAdvanced(unittest.TestCase):
    def test_boundary_and_invalid(self):
        p4 = make_rule(4 * 3600)
        self.assertTrue(p4(14400))
        self.assertFalse(p4(14401))
        with self.assertRaises(ValueError):
            p4(-1)
        with self.assertRaises(ValueError):
            make_rule(-1)


if __name__ == "__main__":
    unittest.main()
