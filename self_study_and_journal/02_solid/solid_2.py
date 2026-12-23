from abc import ABC, abstractmethod

class Chef:
    def cook(self):
        return "Meal ready"

class Cashier:
    def charge(self):
        return "Paid"

class Waiter:
    def serve(self):
        return "Meal served"

if __name__ == "__main__":
    print(Chef().cook())
    print(Cashier().charge())
    print(Waiter().serve())
