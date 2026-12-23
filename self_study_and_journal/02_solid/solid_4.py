from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def print_page(self):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass

class Copier(ABC):
    @abstractmethod
    def copy(self):
        pass

class BasicPrinter(Printer):
    def print_page(self):
        return "Print"

class MultiFunctionPrinter(Printer, Scanner, Copier):
    def print_page(self):
        return "Print"

    def scan(self):
        return "Scan"

    def copy(self):
        return "Copy"

if __name__ == "__main__":
    print(BasicPrinter().print_page())
    print(MultiFunctionPrinter().scan())
    print(MultiFunctionPrinter().copy())
