import unittest


class Summary:
    def __init__(self, repo):
        self.repo = repo

    def count(self):
        return len(self.repo.list_ids())


class EmptyRepo:
    def list_ids(self):
        return []


class BrokenRepo:
    def list_ids(self):
        raise OSError("unavailable")


class TestAdvanced(unittest.TestCase):
    def test_empty_and_error_propagation(self):
        self.assertEqual(Summary(EmptyRepo()).count(), 0)
        with self.assertRaises(OSError):
            Summary(BrokenRepo()).count()


if __name__ == "__main__":
    unittest.main()
