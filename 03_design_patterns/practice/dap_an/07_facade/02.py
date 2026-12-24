class Stock:
    def check(self) -> str:
        return "Stock checked"

class Payment:
    def charge(self) -> str:
        return "Payment recorded"

class Shipping:
    def ship(self) -> str:
        return "Parcel created"

class CheckoutFacade:
    def __init__(self) -> None:
        self.first = Stock()
        self.second = Payment()
        self.third = Shipping()

    def checkout(self) -> str:
        steps = [
            self.first.check(),
            self.second.charge(),
            self.third.ship(),
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = CheckoutFacade()
    print(facade.checkout())
