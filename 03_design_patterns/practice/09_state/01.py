"""Tài liệu nháp và công bố

Cùng sự kiện advance nhưng hành vi tùy trạng thái; Context không dùng if theo nhãn.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class State(ABC):
    label: str

    @abstractmethod
    def advance(self, context: "Document") -> None:
        raise NotImplementedError

class Draft(State):
    label = "Draft"

    def advance(self, context: "Document") -> None:
        ...  # TODO B1

class Published(...):  # TODO B2
    label = "Published"

    def advance(self, context: "Document") -> None:
        ...  # TODO B3

class Document:
    def __init__(self) -> None:
        self.state: State = ...  # TODO B4

    def advance(self) -> None:
        ...  # TODO B5

    @property
    def status(self) -> str:
        return ...  # TODO B6

if __name__ == "__main__":
    context = Document()
    print(context.status)
    context.advance()
    print(context.status)
    context.advance()
    print(context.status)
