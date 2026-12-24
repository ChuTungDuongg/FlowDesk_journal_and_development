"""Kênh tin

Hoàn thiện đăng ký, hủy và thông báo. Observer B không nhận lần cuối.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, value: str) -> None:
        raise NotImplementedError

class Subscriber(...):  # TODO B1
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, value: str) -> None:
        print(f"{self.name}: {value}")

class NewsAgency:
    def __init__(self) -> None:
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self.observers:
            ...  # TODO B2

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self.observers:
            ...  # TODO B3

    def publish(self, value: str) -> None:
        for observer in ...:  # TODO B4
            ...  # TODO B5

if __name__ == "__main__":
    subject = NewsAgency()
    first = Subscriber("A")
    second = Subscriber("B")
    subject.subscribe(first)
    subject.subscribe(second)
    subject.publish("Release")
    subject.unsubscribe(second)
    subject.publish("Patch")
