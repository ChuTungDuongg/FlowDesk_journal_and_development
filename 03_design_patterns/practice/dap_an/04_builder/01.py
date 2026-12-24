from abc import ABC, abstractmethod

class Builder(ABC):
    @abstractmethod
    def first(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def build(self) -> list[str]:
        raise NotImplementedError

class MealBuilder(Builder):
    def __init__(self) -> None:
        self.parts: list[str] = []

    def first(self) -> None:
        self.parts.append("Rice")

    def second(self) -> None:
        self.parts.append("Tea")

    def build(self) -> list[str]:
        result = self.parts.copy()
        self.parts.clear()
        return result

class Director:
    def construct(self, builder: Builder) -> list[str]:
        builder.first()
        builder.second()
        return builder.build()

if __name__ == "__main__":
    builder = MealBuilder()
    product = Director().construct(builder)
    print(product)
    print(builder.parts)
