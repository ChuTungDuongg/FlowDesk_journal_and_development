import unittest


class Clock:
    def __init__(self):
        self.running = True

    def pause(self):
        self.running = False


class PauseCommand:
    def __init__(self, clock):
        self.clock = clock

    def execute(self):
        self.clock.pause()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        clock = Clock()
        PauseCommand(clock).execute()
        self.assertFalse(clock.running)


if __name__ == "__main__":
    unittest.main()
