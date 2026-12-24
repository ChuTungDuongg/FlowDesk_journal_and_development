from abc import ABC, abstractmethod

class Text(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainText(Text):
    def render(self) -> str:
        return "hello"

class TextDecorator(Text):
    def __init__(self, inner: Text) -> None:
        self.inner = inner

    def render(self) -> str:
        return self.inner.render()

class Uppercase(TextDecorator):
    def render(self) -> str:
        return super().render().upper()

class Brackets(TextDecorator):
    def render(self) -> str:
        return "[" + super().render() + "]"

if __name__ == "__main__":
    item: Text = Brackets(Uppercase(PlainText()))
    print(item.render())
