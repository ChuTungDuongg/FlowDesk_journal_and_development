"""Xuất tài liệu giả lập

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

class Loader:
    def load(self) -> str:
        return "Loaded"

class Renderer:
    def render(self) -> str:
        return "Rendered"

class Saver:
    def save(self) -> str:
        return "Saved"

class ExportFacade:
    def __init__(self) -> None:
        self.first = ...  # TODO B1
        self.second = ...  # TODO B2
        self.third = ...  # TODO B3

    def export(self) -> str:
        steps = [
            ...,  # TODO B4
            self.second.render(),
            ...,  # TODO B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = ExportFacade()
    print(...)  # TODO B6
