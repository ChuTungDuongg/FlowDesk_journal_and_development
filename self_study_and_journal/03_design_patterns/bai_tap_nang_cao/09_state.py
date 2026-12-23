import unittest


class Open:
    def transition(self, event):
        if event == "start":
            return InProgress()
        if event == "resolve":
            return Resolved()
        raise ValueError("invalid transition")


class InProgress:
    def transition(self, event):
        if event == "resolve":
            return Resolved()
        raise ValueError("invalid transition")


class Resolved:
    def transition(self, event):
        if event == "close":
            return Closed()
        raise ValueError("invalid transition")


class Closed:
    def transition(self, event):
        raise ValueError("invalid transition")


class TestAdvanced(unittest.TestCase):
    def test_transitions(self):
        self.assertIsInstance(Open().transition("resolve"), Resolved)
        self.assertIsInstance(
            Open()
            .transition("start")
            .transition("resolve")
            .transition("close"),
            Closed,
        )
        with self.assertRaises(ValueError):
            Closed().transition("start")


if __name__ == "__main__":
    unittest.main()
