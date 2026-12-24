"""Fahrenheit sang Celsius

Thiết bị cũ trả Fahrenheit, hợp đồng mới yêu cầu Celsius.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class CelsiusSensor(ABC):
    @abstractmethod
    def read(self) -> float:
        raise NotImplementedError

class FahrenheitSensor:
    def read_fahrenheit(self) -> float:
        return 77.0

class SensorAdapter(...):  # TODO B1
    def __init__(self, sensor: FahrenheitSensor) -> None:
        ...  # TODO B2

    def read(self) -> float:
        value = ...  # TODO B3
        return ...  # TODO B4

if __name__ == "__main__":
    sensor: CelsiusSensor = SensorAdapter(FahrenheitSensor())
    print(sensor.read())
