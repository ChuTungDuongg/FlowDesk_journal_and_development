"""Bộ giao diện sáng và tối

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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

class DarkTheme(...):  # TODO B1
    def first(self) -> Button:
        return ...  # TODO B2

    def second(self) -> Checkbox:
        return ...  # TODO B3

class LightTheme(ThemeFactory):
    def first(self) -> Button:
        return ...  # TODO B4

    def second(self) -> Checkbox:
        return ...  # TODO B5

def client(factory: ThemeFactory) -> str:
    return ...  # TODO B6

if __name__ == "__main__":
    print(client(DarkTheme()))
    print(client(LightTheme()))
