from abc import ABC, abstractmethod

class Bird:
    def eat(self):
        return "Eat"

class FlyingBird(Bird):
    def fly(self):
        return "Fly"

class Sparrow(FlyingBird):
    pass

class Penguin(Bird):
    pass

if __name__ == "__main__":
    for bird in [Sparrow(), Penguin()]:
        print(bird.eat())
    print(Sparrow().fly())
