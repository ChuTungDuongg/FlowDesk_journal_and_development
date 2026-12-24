from abc import ABC, abstractmethod

class Message(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainMessage(Message):
    def render(self) -> str:
        return "ready"

class MessageDecorator(Message):
    def __init__(self, inner: Message) -> None:
        self.inner = inner

    def render(self) -> str:
        return self.inner.render()

class Label(MessageDecorator):
    def render(self) -> str:
        return "INFO: " + super().render()

class Footer(MessageDecorator):
    def render(self) -> str:
        return super().render() + " | done"

if __name__ == "__main__":
    item: Message = Footer(Label(PlainMessage()))
    print(item.render())
