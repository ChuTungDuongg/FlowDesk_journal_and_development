from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, value: str) -> None:
        raise NotImplementedError

class Display(Observer):
    def __init__(self, name: str) -> None:
        self.name = name

    def update(self, value: str) -> None:
        print(f"{self.name}: {value}")

class WeatherStation:
    def __init__(self) -> None:
        self.observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self.observers:
            self.observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self.observers:
            self.observers.remove(observer)

    def publish(self, value: str) -> None:
        for observer in tuple(self.observers):
            observer.update(value)

if __name__ == "__main__":
    subject = WeatherStation()
    first = Display("A")
    second = Display("B")
    subject.subscribe(first)
    subject.subscribe(second)
    subject.publish("30C")
    subject.unsubscribe(second)
    subject.publish("28C")
