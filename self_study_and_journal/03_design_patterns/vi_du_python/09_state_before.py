def press_button(has_money):
    if not has_money:
        return "Insert money first"
    return "Drink dispensed"
print(press_button(False))
