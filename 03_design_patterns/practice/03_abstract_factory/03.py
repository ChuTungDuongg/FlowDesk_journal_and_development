"""Bộ đầu trang và chân trang

Tạo đúng một họ gồm hai sản phẩm liên quan. Không trộn hai họ trong cùng factory.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

from abc import ABC, abstractmethod

class Header(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class Footer(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError

class PlainHeader(Header):
    def render(self) -> str:
        return "Plain header"

class PlainFooter(Footer):
    def render(self) -> str:
        return "Plain footer"

class FancyHeader(Header):
    def render(self) -> str:
        return "Fancy header"

class FancyFooter(Footer):
    def render(self) -> str:
        return "Fancy footer"

class ReportFactory(ABC):
    @abstractmethod
    def first(self) -> Header:
        raise NotImplementedError

    @abstractmethod
    def second(self) -> Footer:
        raise NotImplementedError

class PlainReport(...):  # TODO B1
    def first(self) -> Header:
        return ...  # TODO B2

    def second(self) -> Footer:
        return ...  # TODO B3

class FancyReport(ReportFactory):
    def first(self) -> Header:
        return ...  # TODO B4

    def second(self) -> Footer:
        return ...  # TODO B5

def client(factory: ReportFactory) -> str:
    return ...  # TODO B6

if __name__ == "__main__":
    print(client(PlainReport()))
    print(client(FancyReport()))
