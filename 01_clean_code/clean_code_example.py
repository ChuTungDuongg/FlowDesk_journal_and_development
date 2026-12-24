def seconds_to_ms(seconds):
    return seconds * 1000

TAX_RATE = 0.1
def tax(price):
    return price * TAX_RATE

def is_even(number):
    return number % 2 == 0

def make_report():
    return "report"

def total(prices):
    return sum(prices)

def display(value):
    print(value)

FREE_SHIPPING_MIN = 500
SHIPPING_FEE = 20
def shipping(price):
    if price >= FREE_SHIPPING_MIN:
        return 0
    return SHIPPING_FEE

def average(values):
    if not values:
        raise ValueError("At least one value required")
    return sum(values) / len(values)

# Số lần thử đầu tiên được đánh số 1 để trùng với nhật ký hỗ trợ.
def next_attempt(count):
    return count + 1

def demo():
    print(seconds_to_ms(2))
    print(shipping(500))
    print(average([2, 4]))

if __name__ == "__main__":
    demo()
