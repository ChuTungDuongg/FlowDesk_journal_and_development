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
        self.first = Projector()
        self.second = Audio()
        self.third = Player()

    def watch(self) -> str:
        steps = [
            self.first.on(),
            self.second.prepare(),
            self.third.play(),
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = HomeTheater()
    print(facade.watch())
