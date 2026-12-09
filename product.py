class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.update_quantity(quantity)

    def display_info(self):
        print(f"{self.name} | {self.price:.2f} lei | {self.quantity} buc.")

    def update_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Cantitatea trebuie sa fie pozitiva sau zero.")
        self.quantity = quantity
