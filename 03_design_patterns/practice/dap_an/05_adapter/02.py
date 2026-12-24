from abc import ABC, abstractmethod

class CelsiusSensor(ABC):
    @abstractmethod
    def read(self) -> float:
        raise NotImplementedError

class FahrenheitSensor:
    def read_fahrenheit(self) -> float:
        return 77.0

class SensorAdapter(CelsiusSensor):
    def __init__(self, sensor: FahrenheitSensor) -> None:
        self.sensor = sensor

    def read(self) -> float:
        value = self.sensor.read_fahrenheit()
        return (value - 32) * 5 / 9

if __name__ == "__main__":
    sensor: CelsiusSensor = SensorAdapter(FahrenheitSensor())
    print(sensor.read())
