from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Checkbox(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class DarkButton(Button):
    def render(self) -> str:
        return "Dark button"

class DarkCheckbox(Checkbox):
    def render(self) -> str:
        return "Dark checkbox"

class LightButton(Button):
    def render(self) -> str:
        return "Light button"

class LightCheckbox(Checkbox):
    def render(self) -> str:
        return "Light checkbox"

class ThemeFactory(ABC):
    @abstractmethod
    def first(self) -> Button:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Checkbox:
        raise NotImplementedError

class DarkTheme(ThemeFactory):
    def first(self) -> Button:
        return DarkButton()

    def second(self) -> Checkbox:
        return DarkCheckbox()

class LightTheme(ThemeFactory):
    def first(self) -> Button:
        return LightButton()

    def second(self) -> Checkbox:
        return LightCheckbox()

def client(factory: ThemeFactory) -> str:
    return factory.first().render() + " | " + factory.second().render()

if __name__ == "__main__":
    print(client(DarkTheme()))
    print(client(LightTheme()))
