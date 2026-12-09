class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_products(self):
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.quantity
        return total

    def display_total_value(self):
        print(f"Valoarea inventarului: {self.total_inventory_value():.2f} lei")

    def remove_product(self, name):
        for product in self.products:
            if product.name.casefold() == name.casefold():
                self.products.remove(product)
                return True
        return False
