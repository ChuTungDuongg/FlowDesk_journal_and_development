def checkout(kind, amount):
    if kind == "cash":
        return f"Cash: {amount}"
    if kind == "card":
        return f"Card: {amount}"
    if kind == "momo":
        return f"Momo: {amount}"
    raise ValueError("Unknown method")
print(checkout("cash", 100))
