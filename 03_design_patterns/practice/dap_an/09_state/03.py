from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Job") -> None:
        raise NotImplementedError

class Idle(State):
    label = "Idle"

    def advance(self, context: "Job") -> None:
        context.state = Running()

class Running(State):
    label = "Running"

    def advance(self, context: "Job") -> None:
        context.state = Idle()

class Job:
    def __init__(self) -> None:
        self.state: State = Idle()

    def advance(self) -> None:
        self.state.advance(self)

    @property
    def status(self) -> str:
        return self.state.label

if __name__ == "__main__":
    context = Job()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
