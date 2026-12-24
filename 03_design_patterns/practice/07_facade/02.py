"""Đặt đơn hàng giả lập

Điền lối vào đơn giản điều phối ba subsystem. Các method chỉ trả chuỗi giả lập.
Thay dau ... co TODO B1, B2... bang phan trien khai cua ban.
"""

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
        self.first = ...  # TODO B1
        self.second = ...  # TODO B2
        self.third = ...  # TODO B3

    def checkout(self) -> str:
        steps = [
            ...,  # TODO B4
            self.second.charge(),
            ...,  # TODO B5
        ]
        return " -> ".join(steps)

if __name__ == "__main__":
    facade = CheckoutFacade()
    print(...)  # TODO B6
