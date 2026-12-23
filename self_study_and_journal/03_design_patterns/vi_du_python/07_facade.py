import unittest


class Repository:
    def list_ids(self):
        return ["IT-1", "IT-2"]


class SummaryFacade:
    def __init__(self, repository):
        self.repository = repository

    def count_requests(self):
        return len(self.repository.list_ids())


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(
            SummaryFacade(Repository()).count_requests(), 2
        )


if __name__ == "__main__":
    unittest.main()
