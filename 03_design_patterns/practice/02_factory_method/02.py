"""Đọc PDF và văn bản

Hoàn thiện factory method do lớp con ghi đè; giữ nguyên run trong Creator.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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
    ...  # TODO B1
    def create(self) -> Reader:
        raise NotImplementedError

    def run(self) -> str:
        product = ...  # TODO B2
        return ...  # TODO B3

class PdfImporter(Importer):
    def create(self) -> Reader:
        return ...  # TODO B4

class TextImporter(...):  # TODO B5
    def create(self) -> Reader:
        return ...  # TODO B6

if __name__ == "__main__":
    print(PdfImporter().run())
    print(TextImporter().run())
