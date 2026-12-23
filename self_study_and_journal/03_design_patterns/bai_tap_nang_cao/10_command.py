import unittest


class Clock:
    def __init__(self):
        self.running = True

    def set_running(self, value):
        self.running = value


class SetRunning:
    def __init__(self, clock, value):
        self.clock, self.value = clock, value

    def execute(self):
        self.clock.set_running(self.value)


class TestAdvanced(unittest.TestCase):
    def test_repeat_and_resume(self):
        clock = Clock()
        pause = SetRunning(clock, False)
        pause.execute()
        pause.execute()
        self.assertFalse(clock.running)
        SetRunning(clock, True).execute()
        self.assertTrue(clock.running)


if __name__ == "__main__":
    unittest.main()
