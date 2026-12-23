import unittest
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, video):
        pass

class Subscriber(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, video):
        return f"{self.name}: {video}"

class Channel:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        if observer not in self.observers:
            self.observers.append(observer)

    def unsubscribe(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, video):
        messages = []
        for observer in list(self.observers):
            messages.append(observer.update(video))
        return messages

    def upload_video(self, video):
        return self.notify(video)


class TestExample(unittest.TestCase):
    def test_behavior(self):
        channel = Channel()
        a, b = Subscriber("Dương"), Subscriber("Nam")
        channel.subscribe(a)
        channel.subscribe(a)
        channel.subscribe(b)
        self.assertEqual(channel.upload_video("OOP"), ["Dương: OOP", "Nam: OOP"])
        channel.unsubscribe(b)
        self.assertEqual(channel.upload_video("SOLID"), ["Dương: SOLID"])
        channel.unsubscribe(b)

def demo():
    channel = Channel()
    duong = Subscriber("Dương")
    nam = Subscriber("Nam")
    channel.subscribe(duong)
    channel.subscribe(nam)
    for message in channel.upload_video("Học OOP"):
        print(message)
    channel.unsubscribe(nam)
    for message in channel.upload_video("Học SOLID"):
        print(message)

if __name__ == "__main__":
    demo()
