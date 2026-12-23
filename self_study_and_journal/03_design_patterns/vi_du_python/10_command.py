import unittest
from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

class Light:
    def turn_on(self):
        return "Light on"

    def turn_off(self):
        return "Light off"

class TurnOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.turn_on()

class TurnOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        return self.light.turn_off()

class RemoteControl:
    def __init__(self, command):
        self.command = command

    def set_command(self, command):
        self.command = command

    def press(self):
        return self.command.execute()


class TestExample(unittest.TestCase):
    def test_behavior(self):
        light = Light()
        remote = RemoteControl(TurnOnCommand(light))
        self.assertEqual(remote.press(), "Light on")
        remote.set_command(TurnOffCommand(light))
        self.assertEqual(remote.press(), "Light off")

def demo():
    light = Light()
    remote = RemoteControl(TurnOnCommand(light))
    print(remote.press())
    remote.set_command(TurnOffCommand(light))
    print(remote.press())

if __name__ == "__main__":
    demo()
