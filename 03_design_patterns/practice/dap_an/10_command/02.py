from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError

class Counter:
    def __init__(self) -> None:
        self.value: int = 10

    def set_value(self, value: int) -> None:
        self.value = value

class SetCounter(Command):
    def __init__(self, receiver: Counter, value: int) -> None:
        self.receiver = receiver
        self.value = value
        self.before: int | None = None

    def execute(self) -> None:
        self.before = self.receiver.value
        self.receiver.set_value(self.value)

    def undo(self) -> None:
        if self.before is not None:
            self.receiver.set_value(self.before)

class Invoker:
    def __init__(self) -> None:
        self.history: list[Command] = []

    def run(self, command: Command) -> None:
        command.execute()
        self.history.append(command)

    def undo_last(self) -> None:
        if self.history:
            self.history.pop().undo()

if __name__ == "__main__":
    receiver = Counter()
    invoker = Invoker()
    invoker.run(SetCounter(receiver, 25))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
