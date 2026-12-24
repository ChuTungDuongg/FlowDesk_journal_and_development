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
        self.first = Loader()
        self.second = Renderer()
        self.third = Saver()

    def export(self) -> str:
        steps = [
            self.first.load(),
            self.second.render(),
            self.third.save(),
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = ExportFacade()
    print(facade.export())
