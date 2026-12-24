from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Door") -> None:
        raise NotImplementedError

class Locked(State):
    label = "Locked"

    def advance(self, context: "Door") -> None:
        context.state = Unlocked()

class Unlocked(State):
    label = "Unlocked"

    def advance(self, context: "Door") -> None:
        context.state = Locked()

class Door:
    def __init__(self) -> None:
        self.state: State = Locked()

    def advance(self) -> None:
        self.state.advance(self)

    @property
    def status(self) -> str:
        return self.state.label

if __name__ == "__main__":
    context = Door()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
