from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_document(self, text: str) -> str:
        raise NotImplementedError

class OldPrinter:
    def old_print(self, text: str) -> str:
        return "LEGACY: " + text

class PrinterAdapter(Printer):
    def __init__(self, legacy: OldPrinter) -> None:
        self.legacy = legacy

    def print_document(self, text: str) -> str:
        return self.legacy.old_print(text)

def client(printer: Printer) -> str:
    return printer.print_document("hello")

if __name__ == "__main__":
    print(client(PrinterAdapter(OldPrinter())))
