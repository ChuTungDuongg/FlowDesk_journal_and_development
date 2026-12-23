import unittest

TRANSITIONS = {
    ("OPEN", "start"): "IN_PROGRESS",
    ("OPEN", "resolve"): "RESOLVED",
    ("IN_PROGRESS", "resolve"): "RESOLVED",
    ("RESOLVED", "close"): "CLOSED",
}


def transition(state, event):
    try:
        return TRANSITIONS[(state, event)]
    except KeyError:
        raise ValueError("invalid transition") from None


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(transition("OPEN", "resolve"), "RESOLVED")
        with self.assertRaises(ValueError):
            transition("CLOSED", "start")


if __name__ == "__main__":
    unittest.main()
