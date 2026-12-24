class LegacyMomo:
    def transfer(self, amount):
        return f"Momo transfer: {amount}"
# Client phải biết tên method của nguồn cũ.
print(LegacyMomo().transfer(100))
