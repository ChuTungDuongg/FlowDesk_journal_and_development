from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return f"{self.name}: Gâu"

class Cat(Animal):
    def speak(self):
        return f"{self.name}: Meo"

class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        return self.engine.start()

def demo():
    for animal in [Dog("Milo"), Cat("Mimi")]:
        print(animal.speak())
    print(Car(Engine()).start())

if __name__ == "__main__":
    demo()
