import unittest


class Creator:
    def create(self):
        raise NotImplementedError

    def notify(self, text):
        return self.create().format(text)


class Email:
    def format(self, text):
        return "Email: " + text


class Sms:
    def format(self, text):
        return "SMS: " + text


class EmailCreator(Creator):
    def create(self):
        return Email()


class SmsCreator(Creator):
    def create(self):
        return Sms()


class TestAdvanced(unittest.TestCase):
    def test_both_products(self):
        self.assertEqual(EmailCreator().notify("x"), "Email: x")
        self.assertEqual(SmsCreator().notify("x"), "SMS: x")


if __name__ == "__main__":
    unittest.main()
