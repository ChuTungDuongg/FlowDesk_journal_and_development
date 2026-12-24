from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class Truck(Transport):
    def work(self) -> str:
        return "Road delivery"

class Ship(Transport):
    def work(self) -> str:
        return "Sea delivery"

class Logistics(ABC):
    @abstractmethod
    def create(self) -> Transport:
        raise NotImplementedError

    def run(self) -> str:
        product = self.create()
        return product.work()

class RoadLogistics(Logistics):
    def create(self) -> Transport:
        return Truck()

class SeaLogistics(Logistics):
    def create(self) -> Transport:
        return Ship()

if __name__ == "__main__":
    print(RoadLogistics().run())
    print(SeaLogistics().run())
