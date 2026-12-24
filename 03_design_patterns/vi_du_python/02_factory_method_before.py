def test_vehicle(kind):
    if kind == "car":
        return "Car drives"
    if kind == "motorbike":
        return "Motorbike drives"
    raise ValueError("Unknown vehicle")
print(test_vehicle("car"))
