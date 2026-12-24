from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Document") -> None:
        raise NotImplementedError

class Draft(State):
    label = "Draft"

    def advance(self, context: "Document") -> None:
        context.state = Published()

class Published(State):
    label = "Published"

    def advance(self, context: "Document") -> None:
        context.state = Draft()

class Document:
    def __init__(self) -> None:
        self.state: State = Draft()

    def advance(self) -> None:
        self.state.advance(self)

    @property
    def status(self) -> str:
        return self.state.label

if __name__ == "__main__":
    context = Document()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
