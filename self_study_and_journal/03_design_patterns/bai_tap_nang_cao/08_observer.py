import unittest


class Publisher:
    def __init__(self):
        self.listeners = []

    def subscribe(self, listener):
        self.listeners.append(listener)

    def unsubscribe(self, listener):
        self.listeners.remove(listener)

    def publish(self, event):
        for listener in tuple(self.listeners):
            listener(event)


class TestAdvanced(unittest.TestCase):
    def test_unsubscribe_and_failure_propagates(self):
        a, b = [], []
        pub = Publisher()
        pub.subscribe(a.append)
        pub.subscribe(b.append)
        pub.unsubscribe(a.append)
        pub.publish("ready")
        self.assertEqual(a, [])
        self.assertEqual(b, ["ready"])

        def broken(_):
            raise RuntimeError("listener failed")

        pub.subscribe(broken)
        with self.assertRaises(RuntimeError):
            pub.publish("again")


if __name__ == "__main__":
    unittest.main()
