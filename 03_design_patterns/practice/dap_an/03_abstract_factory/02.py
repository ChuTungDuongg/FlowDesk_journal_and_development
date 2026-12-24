from abc import ABC, abstractmethod

class MainDish(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Drink(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class VegDish(MainDish):
    def render(self) -> str:
        return "Vegetable rice"

class VegDrink(Drink):
    def render(self) -> str:
        return "Soy milk"

class RegularDish(MainDish):
    def render(self) -> str:
        return "Chicken rice"

class RegularDrink(Drink):
    def render(self) -> str:
        return "Lemon tea"

class MealFactory(ABC):
    @abstractmethod
    def first(self) -> MainDish:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Drink:
        raise NotImplementedError

class VegMeal(MealFactory):
    def first(self) -> MainDish:
        return VegDish()

    def second(self) -> Drink:
        return VegDrink()

class RegularMeal(MealFactory):
    def first(self) -> MainDish:
        return RegularDish()

    def second(self) -> Drink:
        return RegularDrink()

def client(factory: MealFactory) -> str:
    return factory.first().render() + " | " + factory.second().render()

if __name__ == "__main__":
    print(client(VegMeal()))
    print(client(RegularMeal()))
