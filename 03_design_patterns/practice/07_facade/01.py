"""Bật rạp phim

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

class Projector:
    def on(self) -> str:
        return "Projector on"

class Audio:
    def prepare(self) -> str:
        return "Volume ready"

class Player:
    def play(self) -> str:
        return "Movie playing"

class HomeTheater:
    def __init__(self) -> None:
        self.first = ...  # TODO B1
        self.second = ...  # TODO B2
        self.third = ...  # TODO B3

    def watch(self) -> str:
        steps = [
            ...,  # TODO B4
            self.second.prepare(),
            ...,  # TODO B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = HomeTheater()
    print(...)  # TODO B6
