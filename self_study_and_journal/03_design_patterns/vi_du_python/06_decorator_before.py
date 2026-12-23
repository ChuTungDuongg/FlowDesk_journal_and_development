def price(milk, sugar):
    total = 20
    if milk:
        total += 5
    if sugar:
        total += 2
    return total
print(price(True, True))
