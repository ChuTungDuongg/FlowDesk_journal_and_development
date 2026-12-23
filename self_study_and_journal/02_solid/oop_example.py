class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError


class Dog(Animal):
    def speak(self):
        return f"{self.name}: gau gau"


assert Dog("Milo").speak() == "Milo: gau gau"

if __name__ == "__main__":
    print(Dog("Milo").speak())
