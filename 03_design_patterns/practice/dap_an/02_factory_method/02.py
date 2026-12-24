from abc import ABC, abstractmethod

class Reader(ABC):
    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError

class PdfReader(Reader):
    def work(self) -> str:
        return "PDF content"

class TextReader(Reader):
    def work(self) -> str:
        return "Text content"

class Importer(ABC):
    @abstractmethod
    def create(self) -> Reader:
        raise NotImplementedError

    def run(self) -> str:
        product = self.create()
        return product.work()

class PdfImporter(Importer):
    def create(self) -> Reader:
        return PdfReader()

class TextImporter(Importer):
    def create(self) -> Reader:
        return TextReader()

if __name__ == "__main__":
    print(PdfImporter().run())
    print(TextImporter().run())
