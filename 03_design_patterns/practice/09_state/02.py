"""Cửa khóa và mở

Cùng sự kiện advance nhưng hành vi tùy trạng thái; Context không dùng if theo nhãn.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Door") -> None:
        raise NotImplementedError

class Locked(State):
    label = "Locked"

    def advance(self, context: "Door") -> None:
        ...  # TODO B1

class Unlocked(...):  # TODO B2
    label = "Unlocked"

    def advance(self, context: "Door") -> None:
        ...  # TODO B3

class Door:
    def __init__(self) -> None:
        self.state: State = ...  # TODO B4

    def advance(self) -> None:
        ...  # TODO B5

    @property
    def status(self) -> str:
        return ...  # TODO B6

if __name__ == "__main__":
    context = Door()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
