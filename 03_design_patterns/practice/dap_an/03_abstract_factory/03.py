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

class PlainReport(ReportFactory):
    def first(self) -> Header:
        return PlainHeader()

    def second(self) -> Footer:
        return PlainFooter()

class FancyReport(ReportFactory):
    def first(self) -> Header:
        return FancyHeader()

    def second(self) -> Footer:
        return FancyFooter()

def client(factory: ReportFactory) -> str:
    return factory.first().render() + " | " + factory.second().render()

if __name__ == "__main__":
    print(client(PlainReport()))
    print(client(FancyReport()))
