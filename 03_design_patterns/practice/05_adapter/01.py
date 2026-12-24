"""Máy in cũ

Client chỉ dùng Printer; Adapter chuyển lời gọi sang OldPrinter.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_document(self, text: str) -> str:
        raise NotImplementedError

class OldPrinter:
    def old_print(self, text: str) -> str:
        return "LEGACY: " + text

class PrinterAdapter(...):  # TODO B1
    def __init__(self, legacy: OldPrinter) -> None:
        ...  # TODO B2

    def print_document(self, text: str) -> str:
        return ...  # TODO B3

def client(printer: Printer) -> str:
    return ...  # TODO B4

if __name__ == "__main__":
    print(client(PrinterAdapter(OldPrinter())))
