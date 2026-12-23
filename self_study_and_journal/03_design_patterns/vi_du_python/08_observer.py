import unittest


class Publisher:
    def __init__(self):
        self.listeners = []

    def subscribe(self, listener):
        self.listeners.append(listener)

    def publish(self, event):
        for listener in self.listeners:
            listener(event)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        seen = []
        pub = Publisher()
        pub.subscribe(seen.append)
        pub.publish("resolved")
        self.assertEqual(seen, ["resolved"])


if __name__ == "__main__":
    unittest.main()
