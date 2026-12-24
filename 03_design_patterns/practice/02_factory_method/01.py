"""Giao hàng đường bộ và đường biển

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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
    ...  # TODO B1
    def create(self) -> Transport:
        raise NotImplementedError

    def run(self) -> str:
        product = ...  # TODO B2
        return ...  # TODO B3

class RoadLogistics(Logistics):
    def create(self) -> Transport:
        return ...  # TODO B4

class SeaLogistics(...):  # TODO B5
    def create(self) -> Transport:
        return ...  # TODO B6

if __name__ == "__main__":
    print(RoadLogistics().run())
    print(SeaLogistics().run())
