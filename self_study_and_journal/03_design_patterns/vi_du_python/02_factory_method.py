import unittest


class Creator:
    def create_message(self):
        raise NotImplementedError

    def notify(self, text):
        return self.create_message().format(text)


class EmailMessage:
    def format(self, text):
        return "Email: " + text


class EmailCreator(Creator):
    def create_message(self):
        return EmailMessage()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(EmailCreator().notify("Trễ"), "Email: Trễ")


if __name__ == "__main__":
    unittest.main()
