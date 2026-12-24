from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def undo(self) -> None:
        raise NotImplementedError

class Light:
    def __init__(self) -> None:
        self.value: bool = False

    def set_value(self, value: bool) -> None:
        self.value = value

class SetLight(Command):
    def __init__(self, receiver: Light, value: bool) -> None:
        self.receiver = receiver
        self.value = value
        self.before: bool | None = None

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
    receiver = Light()
    invoker = Invoker()
    invoker.run(SetLight(receiver, True))
    print(receiver.value)
    invoker.undo_last()
    print(receiver.value)
